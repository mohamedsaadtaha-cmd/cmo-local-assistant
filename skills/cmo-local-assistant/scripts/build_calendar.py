#!/usr/bin/env python3
"""
build_calendar.py: turn a calendar JSON (see references/calendar-workflow.md)
into a styled, multi-sheet Excel workbook, plus optional CSV and .ics files.

Usage:
    python3 build_calendar.py calendar.json [--out DIR] [--csv] [--ics]

Sheets: Overview, Full Calendar, one per platform, Videos, Week 1..N.
Arabic ("language": "ar") makes every sheet right-to-left.
Requires: openpyxl (pip install openpyxl)
"""
import argparse
import csv
import json
import os
import re
import sys
import uuid
from datetime import datetime, timedelta

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("openpyxl is required: pip install openpyxl")

# ── Column definitions: key, English label, Arabic label, width ─────────
COLUMNS = [
    ("week", "Week", "الأسبوع", 7),
    ("date", "Date", "التاريخ", 12),
    ("best_time", "Time", "الوقت", 10),
    ("platform", "Platform", "المنصة", 14),
    ("pillar", "Pillar", "المحور", 18),
    ("occasion", "Occasion", "المناسبة", 14),
    ("topic", "Topic", "الموضوع", 26),
    ("format", "Format", "الصيغة", 16),
    ("language", "Language", "اللغة / اللهجة", 14),
    ("hook", "Hook", "الخطّاف", 34),
    ("post_copy", "Post Copy", "نص التصميم", 40),
    ("carousel_slides", "Carousel Slides", "شرائح الكاروسيل", 48),
    ("video_script", "Video Script", "سكربت الفيديو", 60),
    ("stories_plan", "Stories Plan", "خطة الستوري", 44),
    ("youtube_spec", "YouTube Spec", "مواصفات يوتيوب", 50),
    ("pinterest_spec", "Pinterest Spec", "مواصفات بنترست", 40),
    ("meme_concept", "Meme Concept", "فكرة الميم", 40),
    ("visual", "Visual Direction", "التوجيه البصري", 36),
    ("caption", "Caption", "الكابشن", 46),
    ("back_translation", "Back-translation", "الترجمة العكسية", 40),
    ("hashtags", "Hashtags", "الهاشتاقات", 28),
    ("cta", "CTA", "الدعوة لإجراء", 22),
    ("trending_audio_note", "Audio Note", "ملاحظة الصوت", 26),
    ("creator_brief", "Creator Brief", "بريف المؤثر", 40),
    ("status", "Status", "الحالة", 10),
]
WEEK_KEYS = ["date", "best_time", "platform", "format", "topic", "hook", "caption", "cta", "status"]
VIDEO_KEYS = ["week", "date", "platform", "format", "topic", "hook", "video_script",
              "trending_audio_note", "creator_brief", "caption", "cta"]
VIDEO_FIELDS = ("video_script",)

PLATFORM_COLORS = {
    "instagram": "F6D6E8", "reels": "F3C6DE", "stories": "FBE3EF", "tiktok": "D9F2F2",
    "snapchat": "FFF7B3", "x": "E3E3E3", "twitter": "E3E3E3", "facebook": "D6E2FA",
    "youtube": "FAD4D4", "shorts": "FCE0E0", "linkedin": "D3E7F5", "whatsapp": "D6F5DD",
    "telegram": "D6EEFA", "threads": "EBE3F5", "pinterest": "F8D9D9", "reddit": "FFE2D1",
}
DEFAULT_ROW = "F7F7F7"


def platform_color(name):
    n = (name or "").lower()
    # most specific first (e.g. "Instagram Reels" → reels, "YouTube Shorts" → shorts)
    for key in ("reels", "stories", "shorts"):
        if key in n:
            return PLATFORM_COLORS[key]
    for key, col in PLATFORM_COLORS.items():
        if re.search(rf"\b{re.escape(key)}\b", n):
            return col
    return DEFAULT_ROW


def safe_sheet_name(name, used):
    base = re.sub(r"[\[\]:*?/\\]", "-", str(name)).strip() or "Sheet"
    base = base[:31]
    cand, i = base, 2
    while cand.lower() in used:
        suffix = f" ({i})"
        cand = base[:31 - len(suffix)] + suffix
        i += 1
    used.add(cand.lower())
    return cand


def safe_filename(s):
    return re.sub(r"[^\w\-]+", "-", str(s), flags=re.UNICODE).strip("-") or "calendar"


def as_text(v):
    if v is None:
        return ""
    if isinstance(v, (list, tuple)):
        return "\n".join(as_text(x) for x in v)
    if isinstance(v, dict):
        return "\n".join(f"{k}: {as_text(x)}" for k, x in v.items())
    return str(v)


class Styler:
    def __init__(self, rtl, colors):
        self.rtl = rtl
        self.primary = (colors or {}).get("primary", "1A1A2E").lstrip("#")
        self.accent = (colors or {}).get("accent", "E87B3A").lstrip("#")
        self.font_name = "Arial"  # renders Arabic and Turkish reliably
        side = Side(style="thin", color="D0D0D0")
        self.border = Border(left=side, right=side, top=side, bottom=side)

    def align(self, wrap=True, h=None):
        return Alignment(horizontal=h or ("right" if self.rtl else "left"), vertical="top",
                         wrap_text=wrap, readingOrder=2 if self.rtl else 1)

    def setup(self, ws):
        ws.sheet_view.rightToLeft = self.rtl

    def write(self, ws, r, c, value, bold=False, size=10, color="1A1A2E", fill=None, border=True):
        text = as_text(value)
        cell = ws.cell(row=r, column=c, value=text)
        if text.startswith("="):  # never let copy become a formula
            cell.data_type = "s"
        cell.font = Font(name=self.font_name, bold=bold, size=size, color=color)
        cell.alignment = self.align()
        if fill:
            cell.fill = PatternFill("solid", fgColor=fill)
        if border:
            cell.border = self.border
        return cell

    def title(self, ws, text, ncols):
        self.setup(ws)
        self.write(ws, 1, 1, text, bold=True, size=14, color="FFFFFF", fill=self.primary, border=False)
        if ncols > 1:
            ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
        ws.row_dimensions[1].height = 28


def label(key, rtl):
    for k, en, ar, _ in COLUMNS:
        if k == key:
            return f"{ar}\n{en}" if rtl else en
    return key


def width(key):
    for k, _, _, w in COLUMNS:
        if k == key:
            return w
    return 20


def used_keys(posts, keys):
    return [k for k in keys if any(as_text(p.get(k)).strip() for p in posts)]


def table_sheet(wb, st, name, title, posts, keys, used):
    ws = wb.create_sheet(safe_sheet_name(name, used))
    keys = used_keys(posts, keys) or ["topic"]
    st.title(ws, title, len(keys))
    for ci, k in enumerate(keys, 1):
        st.write(ws, 2, ci, label(k, st.rtl), bold=True, color="FFFFFF", fill=st.accent)
        ws.column_dimensions[get_column_letter(ci)].width = width(k)
    ws.row_dimensions[2].height = 32 if st.rtl else 20
    for ri, p in enumerate(posts, 3):
        fill = platform_color(p.get("platform"))
        longest = 0
        for ci, k in enumerate(keys, 1):
            st.write(ws, ri, ci, p.get(k), bold=(k == "hook"), fill=fill)
            txt = as_text(p.get(k))
            lines = sum(max(1, len(line) // max(8, int(width(k) * 1.1)) + 1) for line in txt.split("\n"))
            longest = max(longest, lines)
        ws.row_dimensions[ri].height = min(400, max(30, 13 * longest))
    ws.freeze_panes = "A3"
    ws.auto_filter.ref = f"A2:{get_column_letter(len(keys))}{max(2, len(posts) + 2)}"
    return ws


def overview_sheet(wb, st, data, posts, used):
    ws = wb.active
    ws.title = safe_sheet_name("Overview" if not st.rtl else "نظرة عامة", used)
    st.title(ws, f"{data.get('brand', '')} · {data.get('month', '')} · {data.get('market', '')}", 4)
    for c, w in zip("ABCD", (24, 18, 18, 60)):
        ws.column_dimensions[c].width = w
    r = 3

    def section(head):
        nonlocal r
        r += 1
        st.write(ws, r, 1, head, bold=True, size=12, color="FFFFFF", fill=st.accent)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        r += 1

    if data.get("narrative"):
        section("Monthly narrative / السرد الشهري" if st.rtl else "Monthly narrative")
        st.write(ws, r, 1, data["narrative"])
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        ws.row_dimensions[r].height = 45
        r += 1
    if data.get("pillars"):
        section("Pillars / المحاور" if st.rtl else "Pillars")
        for p in data["pillars"]:
            st.write(ws, r, 1, p.get("name"), bold=True)
            st.write(ws, r, 2, p.get("description"))
            ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
            r += 1
    if data.get("key_dates"):
        section("Key dates / التواريخ المهمة" if st.rtl else "Key dates")
        for d in data["key_dates"]:
            st.write(ws, r, 1, d.get("date"))
            st.write(ws, r, 2, d.get("occasion"), bold=True)
            st.write(ws, r, 3, d.get("note"))
            ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4)
            r += 1
    section("Platform plan / خطة المنصات" if st.rtl else "Platform plan")
    plan = data.get("platform_plan") or [{"platform": p} for p in sorted({x.get("platform", "") for x in posts})]
    counts = {}
    for p in posts:
        counts[p.get("platform", "")] = counts.get(p.get("platform", ""), 0) + 1
    for h, ci in (("Platform", 1), ("Tier", 2), ("Posts", 3), ("Reason", 4)):
        st.write(ws, r, ci, h, bold=True)
    r += 1
    for p in plan:
        name = p.get("platform", "")
        fill = platform_color(name)
        st.write(ws, r, 1, name, bold=True, fill=fill)
        st.write(ws, r, 2, p.get("tier"), fill=fill)
        st.write(ws, r, 3, str(counts.get(name, 0)), fill=fill)
        st.write(ws, r, 4, p.get("reason"), fill=fill)
        r += 1
    st.write(ws, r, 1, "Total", bold=True)
    st.write(ws, r, 3, str(len(posts)), bold=True)


def sort_key(p):
    return (str(p.get("date", "")), str(p.get("best_time", "")), str(p.get("platform", "")))


def write_csv(path, posts):
    keys = [k for k, *_ in COLUMNS]
    with open(path, "w", newline="", encoding="utf-8-sig") as f:  # BOM so Excel reads Arabic
        w = csv.writer(f)
        w.writerow(keys)
        for p in posts:
            row = []
            for k in keys:
                v = as_text(p.get(k))
                if v[:1] in ("=", "+", "-", "@"):
                    v = "'" + v
                row.append(v)
            w.writerow(row)


def ics_escape(s):
    return as_text(s).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def ics_fold(line):
    out, b = [], line.encode("utf-8")
    while len(b) > 75:
        cut = 75
        while cut > 0 and (b[cut] & 0xC0) == 0x80:  # don't split a UTF-8 character
            cut -= 1
        out.append(b[:cut].decode("utf-8"))
        b = b" " + b[cut:]
    out.append(b.decode("utf-8"))
    return "\r\n".join(out)


def write_ics(path, data, posts):
    stamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//cmo-local-assistant//calendar//EN",
             f"X-WR-CALNAME:{ics_escape(data.get('brand', ''))} {ics_escape(data.get('month', ''))}"]
    skipped = 0
    for p in posts:
        try:
            day = datetime.strptime(str(p.get("date", ""))[:10], "%Y-%m-%d")
        except ValueError:
            skipped += 1
            continue
        m = re.match(r"(\d{1,2}):(\d{2})", str(p.get("best_time", "")))
        lines += ["BEGIN:VEVENT", f"UID:{uuid.uuid4()}@cmo-local-assistant", f"DTSTAMP:{stamp}"]
        if m:  # floating local time: shows at that clock time in the viewer's calendar
            start = day.replace(hour=int(m.group(1)), minute=int(m.group(2)))
            lines += [f"DTSTART:{start:%Y%m%dT%H%M%S}", f"DTEND:{start + timedelta(minutes=30):%Y%m%dT%H%M%S}"]
        else:
            lines += [f"DTSTART;VALUE=DATE:{day:%Y%m%d}", f"DTEND;VALUE=DATE:{day + timedelta(days=1):%Y%m%d}"]
        summary = f"[{p.get('platform', '')}] {p.get('topic') or p.get('hook') or ''}"
        desc = "\n".join(f"{k.upper()}: {as_text(p.get(k))}" for k in
                         ("format", "hook", "caption", "hashtags", "cta") if p.get(k))
        lines += [ics_fold(f"SUMMARY:{ics_escape(summary)}"), ics_fold(f"DESCRIPTION:{ics_escape(desc)}"),
                  "END:VEVENT"]
    lines.append("END:VCALENDAR")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(lines) + "\r\n")
    return skipped


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json_file")
    ap.add_argument("--out", default=".", help="output folder (default: current folder)")
    ap.add_argument("--csv", action="store_true", help="also write a flat CSV")
    ap.add_argument("--ics", action="store_true", help="also write an .ics calendar file")
    a = ap.parse_args()

    with open(a.json_file, encoding="utf-8") as f:
        data = json.load(f)
    posts = sorted(data.get("posts", []), key=sort_key)
    if not posts:
        sys.exit("No posts found in JSON ('posts' list is empty).")
    for i, p in enumerate(posts, 1):
        p.setdefault("status", "Draft")
        p["_num"] = i

    rtl = str(data.get("language", "")).lower().startswith("ar")
    st = Styler(rtl, data.get("brand_colors"))
    wb, used = Workbook(), set()
    all_keys = [k for k, *_ in COLUMNS]

    overview_sheet(wb, st, data, posts, used)
    table_sheet(wb, st, "Full Calendar", f"Full Calendar · {data.get('month', '')}", posts, all_keys, used)

    platforms = []
    for p in posts:
        if p.get("platform") and p["platform"] not in platforms:
            platforms.append(p["platform"])
    for plat in platforms:
        sub = [p for p in posts if p.get("platform") == plat]
        table_sheet(wb, st, plat, f"{plat} · {len(sub)} posts", sub, all_keys, used)

    vids = [p for p in posts if any(as_text(p.get(k)).strip() for k in VIDEO_FIELDS)]
    if vids:
        table_sheet(wb, st, "Videos", f"Video scripts · {len(vids)}", vids, VIDEO_KEYS, used)

    weeks = sorted({int(p["week"]) for p in posts if str(p.get("week", "")).isdigit()})
    for wk in weeks:
        sub = [p for p in posts if str(p.get("week")) == str(wk)]
        table_sheet(wb, st, f"Week {wk}", f"Week {wk} · {len(sub)} posts", sub, WEEK_KEYS, used)

    os.makedirs(a.out, exist_ok=True)
    base = f"{safe_filename(data.get('month', 'Month'))}-{safe_filename(data.get('brand', 'Brand'))}-Social-Calendar"
    xlsx = os.path.join(a.out, base + ".xlsx")
    try:
        wb.save(xlsx)
    except PermissionError:
        sys.exit(f"Can't write {xlsx}: close it in Excel and run again.")
    print(f"SAVED: {xlsx}  ({len(posts)} posts, {len(platforms)} platforms, {len(weeks)} weeks)")
    if a.csv:
        write_csv(os.path.join(a.out, base + ".csv"), posts)
        print(f"SAVED: {os.path.join(a.out, base + '.csv')}")
    if a.ics:
        skipped = write_ics(os.path.join(a.out, base + ".ics"), data, posts)
        print(f"SAVED: {os.path.join(a.out, base + '.ics')}" + (f"  ({skipped} posts without YYYY-MM-DD date skipped)" if skipped else ""))


if __name__ == "__main__":
    main()
