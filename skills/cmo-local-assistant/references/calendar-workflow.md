# Calendar Workflow: research → brief → approval → calendar

Use for any monthly or campaign content calendar. Read `platform-selector.md` first if platforms aren't fixed and `platform-profiles.md` before writing any post.

**The one mandatory pause is the Narrative Brief (Phase 4).** It includes the platform recommendation. Don't ask for approval anywhere else in this workflow.

---

## Phase 1: Study the brand

- Fetch the brand website (homepage + up to 5 key pages: product, services, offers, about, pricing).
- Extract **BRAND_PROFILE**: USPs, product pillars, owned terms/product names, ICP and pain points, tone of voice (and what it avoids), current visual identity/colours.
- If the brand's social profiles are accessible, note format mix, hook style, caption length, hashtag habits, what visibly performs. Many platforms block logged-out viewing: if a profile can't be read, **say so** and ask the user for screenshots or analytics exports instead of guessing.
- If an audit (`audit-and-competitors.md`) ran earlier in the conversation, use its findings.

## Phase 2: Keywords

Store **RESEARCH_KEYWORDS** in the languages people actually use:
- Primary category terms (Arabic dialect + Fosha + English/Arabizi variants)
- Pain-point phrases in the audience's own words
- Competitor names and alternatives
- Audience roles/personas

## Phase 3: Market and community research (last 30 days + target month)

Use web search (and `/last30days` or social-listening tools if available):
1. What the audience in this market is talking about in the category
2. Pain points and complaints (forums, comments, app reviews, X threads)
3. Category trends and competitor moves this month
4. **Occasions in the target month for this market**: look up exact dates (Ramadan, Eid al-Fitr, Eid al-Adha, Islamic New Year, Mawlid, national days, Founding Day, White Friday, back to school, local football fixtures, payday cycles, summer travel)
5. Platform trends: trending formats, sounds and hashtags in the target market

Cite sources. Separate facts from judgment.

## Phase 4: Narrative Brief (APPROVAL GATE)

Present this, then stop and wait for approval or edits:

```
# [BRAND] · [MONTH YEAR] · [MARKET > SUB-REGION] Narrative Brief

## Platform Recommendation
[table + tiers from platform-selector.md, with sources]

## Key Dates This Month
[date: occasion: implication for content/timing]

## What the Audience Is Talking About
[3–5 bullets, source cited]

## Pain Points Surfaced
[3–5 specific frustrations, source cited]

## Landscape Signals
[competitor moves, trends, category shifts]

## How [BRAND] Answers This
[pain point → one-sentence brand response]

## Monthly Narrative
[1–2 sentences: the through-line for every post]

## Narrative Pillars (3–4)
1. [Pillar]: [one line]

## Language & Tone This Month
[dialect/register per platform, tone, why]

## Platform Strategy Notes
[per-platform angle: e.g. "Snapchat: daily behind-the-scenes Stories from the Ramadan tent"]

## Content Mix & Volume
[per platform: number of posts, format split]
```

## Phase 5: Write the calendar

### Weekly arc

Default arc for 4 weeks: **Week 1 plant the problem → Week 2 insight → Week 3 proof → Week 4 authority + action**. For a 5-week month, add Week 5 as a recap/conversion week. **Occasions override the arc**: in Ramadan, run a Ramadan narrative (anticipation → daily ritual → giving → Eid countdown → Eid).

### Volume

Use the volumes agreed in the brief. Defaults by tier (per month):

| Tier | Volume |
|---|---|
| Primary | 12–20 posts (or 20–30 for TikTok/Snapchat Spotlight); daily Story themes where Stories exist |
| Secondary | 6–10 posts |
| Test | 4–8 posts with one success metric |

If the total is above ~60 pieces, write and save **week by week** (append to the same JSON) so quality doesn't drop in later weeks.

### Post fields

Write each piece as one JSON object (the format `scripts/build_calendar.py` expects). Include only the fields that apply:

```json
{
  "week": 1,
  "date": "2027-02-14",
  "platform": "TikTok",
  "pillar": "Pillar name",
  "occasion": "Founding Day",
  "topic": "What the post is about",
  "format": "POV video",
  "language": "Saudi Najdi",
  "hook": "Scroll-stopping first line / first second",
  "post_copy": "Text that goes ON the image/slide/screen",
  "carousel_slides": "S1: … | S2: … | S3: …",
  "video_script": "Scene table or timestamped script",
  "stories_plan": "Frame 1: … (poll) | Frame 2: …",
  "youtube_spec": "TITLE: … THUMBNAIL: … CHAPTERS: …",
  "pinterest_spec": "Title / description / board / link",
  "meme_concept": "FORMAT / panels / caption / style",
  "visual": "Design brief",
  "caption": "Platform-native caption in the right dialect",
  "back_translation": "English back-translation of caption + hook",
  "hashtags": "#…",
  "cta": "One clear CTA",
  "trending_audio_note": "Where trending local sound goes",
  "creator_brief": "If a creator/influencer posts it: profile, talking points, disclosure",
  "best_time": "21:30 AST",
  "status": "Draft"
}
```

### Content rules (every piece)

1. Hooks never start with "We", "Our", "نحن", "إحنا", or the brand name.
2. The audience must feel seen before the brand appears.
3. One idea, one hook, one CTA per piece.
4. Banned clichés. English: leverage, synergy, excited to announce, game-changing, seamless, robust. Arabic: "يسعدنا أن نعلن", "الأفضل على الإطلاق", "حلول مبتكرة" (unless given a concrete meaning), "نقلة نوعية".
5. Platform-native or rewrite: TikTok must feel like TikTok, LinkedIn like LinkedIn.
6. Dialect copy gets an English back-translation in the calendar (`back_translation` field).
7. Run the Cultural Safety Check (SKILL.md §4) on every piece.

### Video / Reel / Snap script format

Use the CMO scene table:

| Scene | Duration | Visual / Setting | Camera | Dialogue / VO | Audio / SFX | On-screen text |

Default arc for ~60s: Hook (0–5s) → Problem (5–20s) → Reframe (20–35s) → Answer (35–50s) → CTA (50–60s). For TikTok/Snapchat: on-screen text and first word at 0s, 15–45s, end with a comment-bait line in dialect.

### Meme concepts

Use a meme only when it amplifies the message. Prefer **locally recognised formats** (e.g. regionally viral reaction formats, classic Arab TV/film moments) over US-centric ones, but **don't reproduce copyrighted film/TV stills or celebrity faces in paid or brand posts without rights**. Describe a re-shot or illustrated version instead. Each concept: FORMAT, panel-by-panel description, caption line, style notes.

## Phase 6: Build the spreadsheet

1. Save all posts plus brief metadata as JSON:
```json
{
  "brand": "Brand",
  "month": "February 2027",
  "market": "Saudi Arabia > Riyadh",
  "language": "ar",
  "narrative": "Monthly narrative sentence",
  "pillars": [{"name": "…", "description": "…"}],
  "key_dates": [{"date": "2027-02-22", "occasion": "Founding Day", "note": "…"}],
  "platform_plan": [{"platform": "TikTok", "tier": "Primary", "reason": "…"}],
  "brand_colors": {"primary": "0F3D3E", "accent": "E8A33D"},
  "posts": [ … ]
}
```
2. Run:
```bash
python3 "<skill-dir>/scripts/build_calendar.py" calendar.json --out "<output-dir>" --csv --ics
```
   - `language: "ar"` makes every sheet right-to-left. Use `"en"` or `"tr"` for left-to-right.
   - `--csv` also writes a flat CSV; `--ics` writes a calendar file for Google/Apple Calendar.
   - Requires `openpyxl` (`pip install openpyxl`).
3. Sheets produced: Overview · Full Calendar · one sheet per platform · Videos · Week 1…N. Columns appear only if at least one post uses them.
4. Default output folder: the user's working folder (ask if unclear). File name: `[Month-Year]-[Brand]-Social-Calendar.xlsx`.

If code execution isn't available (e.g. some chat surfaces), deliver the calendar as a table/CSV instead and offer the spreadsheet later.
