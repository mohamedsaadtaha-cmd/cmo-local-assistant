# Social Audit & Competitor Intelligence

Two modes that can run alone or before a calendar (Full Suite: Audit → Competitors → Calendar).

## Evidence rule (applies to both modes)

Most social platforms (Instagram, TikTok, Facebook, LinkedIn, X, Snapchat) block or limit logged-out viewing, so fetched pages are often empty or partial. Never fill the gap with guesses dressed as data. Tag every metric:

- **[Data]**: from the user's analytics exports/screenshots (best)
- **[Observed]**: seen directly on a public page or search result, with link + date
- **[Estimate]**: reasoned approximation; say what it's based on
- **[Not visible]**: couldn't access; don't score it

**Start by asking for data** (one message): "For an accurate audit, share exports or screenshots from Meta Business Suite, TikTok Analytics, Snapchat Insights, X Analytics, LinkedIn Page Analytics, YouTube Studio (last 90 days: followers, reach, engagement, top posts). Otherwise I'll audit from public signals and label what's estimated." Then proceed with whatever you have.

Scores built mostly on [Estimate]/[Not visible] inputs must be shown as a range (e.g. "55–65/100, low confidence").

---

## Mode: Social Audit

### A1: Channel discovery
Search `[brand] site:instagram.com`, `site:tiktok.com`, `site:snapchat.com`, `site:x.com`, `site:facebook.com`, `site:youtube.com`, `site:linkedin.com/company`, plus WhatsApp Channel / Telegram if relevant. Also check the website footer. List channels found with URLs and confirm with the user in one line before auditing.

### A2: Per-channel audit

**Profile health (/10):** logo quality (2) · banner/cover current & on-brand (2) · bio clear, keyword, CTA/link, correct language for market (3) · contact/WhatsApp/website link works (1) · pinned post/Highlights used well (2).

**Content performance (last 20–30 posts or 90 days):**
- Posting frequency vs the tier target in `platform-profiles.md`
- Format mix (% static / carousel / video / Stories / Spotlight)
- Engagement rate (interactions ÷ followers, or ÷ reach if [Data]): Excellent > 5% · Good 2–5% · Average 0.5–2% · Poor < 0.5% (rough benchmarks; vary by platform and follower size, so say so)
- Top 3 and bottom 3 posts: what they share (format, topic, hook, dialect, timing)
- Hook quality: Strong / Weak / Absent
- CTA usage: Consistent / Occasional / Never
- **Language fit:** right dialect/register for this market and platform? Mixed dialects? Translated-sounding copy?
- **Cultural fit:** any safety-check issues (SKILL.md §4)
- Visual consistency: Strong / Moderate / Inconsistent
- Platform-native vs cross-posted: Original / Mixed / Cross-posted
- **Occasion readiness:** did they show up for the last Ramadan/Eid/national day, and how well?

**Community:** comment quality, reply rate and speed, reply language, DM/WhatsApp responsiveness (if testable).

### A3: Audit report

Save as a document (`[Brand]-Social-Audit-[YYYY-MM-DD]`):

```
# [Brand] Social Media Audit · [Market] · [Date]
Data basis: [what was [Data] vs [Observed] vs [Estimate]]

## Executive Summary
Overall Social Health: [X/100 or range, confidence]
[3–5 sentences: what works, what's broken, #1 priority]
Top 3 wins · Top 3 critical issues

## Platform Fit Check
[run platform-selector.md: are they on the right platforms for this market/audience? missing a Primary? wasting effort on a Skip?]

## Per Platform: [Platform] · [Score]
Profile health · Content performance · Language & cultural fit · Best patterns · What's not working · 3 recommendations (specific, measurable)

## Cross-Platform
Voice consistency · Visual consistency · Repurposing (strategic / ad hoc / copy-paste) · Effort vs opportunity

## Priority Action Plan
| # | Action | Platform | Expected impact | Effort |
```

---

## Mode: Competitor Intelligence

### C1: Competitor discovery
If not given: search `[brand] competitors [market]`, `best [category] [city/country] [year]`, app-store "similar apps", local comparison/review sites, and who bids on the same keywords. Propose 3–6 direct competitors (include at least one local/regional challenger, not only global brands). **Confirm the list with the user before C2**: they may have strategic reasons to include or exclude names.

### C2: Per-competitor, per-platform
Follower count + trend · posting frequency · main formats · top content (topics, formats, hooks) · dialect/register · tone · hashtag use · engagement estimate · campaigns and series · influencer/creator use · occasion campaigns (Ramadan, national days, White Friday) · **what they're not doing**. Apply the evidence tags.

### C3: Gap analysis
- **Angle gaps:** audience questions/pain points nobody answers
- **Format gaps:** formats nobody in the category uses in this market (e.g. no one does Snapchat Stories, no one does YouTube tutorials in dialect)
- **Language gaps:** everyone in Fosha/English → room for warm dialect; everyone in slang → room for an authoritative White Arabic voice
- **Platform gaps:** strong platforms (per selector) competitors ignore
- **Occasion gaps:** occasions competitors miss or handle generically
- **Community gaps:** competitors not replying, not on WhatsApp, not using creators
- **Narrative gaps:** an unclaimed position or story

### C4: Competitor report

Save as a document (`[Brand]-Competitor-Intel-[YYYY-MM-DD]`):

```
# [Brand] Competitor Intelligence · [Market] · [Date]
Competitors: [list] · Data basis: [tags summary]

## Executive Summary (3–5 sentences)

## Comparison Matrix: one per platform where 2+ are active
| Metric | Brand | Comp A | Comp B | Comp C |
(followers, posts/week, engagement est., main format, dialect/register, top topics, creator use)

## What Works for Competitors (per competitor: platform, format, why it works, example link)
## What's Not Working (patterns across competitors)

## Whitespace Opportunities
High-impact (own first): gap · why nobody does it · how to own it · platforms · effort
Medium-impact · Emerging (watch)

## Recommended Positioning
Content · Tone & dialect · Platforms · Formats

## 30-Day Action Plan
| Week | Action | Platform | Goal |
```

---

## Full Suite

Run Audit → Competitors → Calendar. In the Narrative Brief, explicitly carry over: audit weaknesses → fix this month; competitor gaps → angles to own; best formats from the audit → do more of them; platform-fit findings → the platform recommendation.
