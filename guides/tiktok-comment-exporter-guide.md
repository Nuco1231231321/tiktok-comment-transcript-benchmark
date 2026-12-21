# How to Export TikTok Comments to Excel (.xlsx), CSV, or JSON Without Login (2026 Practical Guide + 5,041-Comment Field Test)

You just spotted a TikTok video with 1,500 comments packed with buyer questions, product complaints, creator feedback, or giveaway entries.

Now you want those comments in Excel or Google Sheets so you can actually search, sort, filter, or pick a fair winner—**without installing a sketchy Chrome extension on your work laptop and without typing your TikTok password into a third-party site**.

Sounds simple—until you actually try it. Most people hit one of three frustrating surprises the moment they open a raw TikTok CSV in Excel:

1. **Every comment ID turns into `7.71045E+18`** (and Excel silently overwrites the last 4 digits with `0000`, making it impossible to match replies to their parent comment).
2. **Comments starting with `@username`, `+1`, `-`, or `=` turn into `#NAME?` or `#ERROR!` formulas.**
3. **Half the usernames and emoji turn into garbled characters (`ðŸš€ðŸ”¥`)** because desktop Excel ignores plain UTF-8 without a Byte Order Mark.

![Why opening a raw TikTok CSV in Excel breaks 19-digit IDs, formulas, and emoji vs. a native text-locked .xlsx export](../images/01-excel-csv-vs-xlsx-comparison.png)

This guide shows you **how to export public TikTok comments cleanly in under 2 minutes**, which file format to pick (`XLSX` vs `CSV` vs `JSON`), **4 ready-to-use Excel/Sheets formulas** once you open the file, and **real field-test numbers across 5 viral public threads (5,041 comments)** so you know exactly what to expect before you start.

---

## Who actually needs a TikTok comment export (4 real workflows)

Before touching any tool, it helps to be clear on what you want out of the spreadsheet—because that decides which columns matter most:

- **E-commerce & DTC product research**: Filter comments by questions (`"where"`, `"price"`, `"link"`, `"shipping"`, `"worth it"`) to extract real buyer objections directly from competitor viral videos.
- **Auditable giveaways & creator contests**: Export every entry with its unique `comment_id`, `username`, and stable numeric `user_id` (so even if a winner changes their `@handle` later, you still have proof of who won).
- **Brand sentiment & community management**: Keep `is_reply` and `parent_comment_id` intact so you can separate top-level praise from buried complaints inside reply threads.
- **Social media & academic research**: Download clean ISO-8601 UTC timestamps (`created_at`) and string IDs ready for Python, R, or BI dashboards without maintaining a fragile scraper.

---

## Step-by-step: Export TikTok comments without login or a Chrome extension

For this walkthrough, we use [TikExporter's TikTok Comment Exporter](https://tikexporter.com/tiktok-comment-exporter), which runs completely in the browser (no TikTok account required, no browser extension to install, safe on managed company laptops).

### Step 1: Copy any public TikTok video link
Open the public TikTok video on desktop or mobile and copy its URL:
- Standard link: `https://www.tiktok.com/@nasa/video/7718139637323058445`
- Mobile short link: `https://vm.tiktok.com/...` (resolved automatically on the server)

*(Tip: If you only know the creator's `@username`, you can open their profile first and click into any public video from the grid.)*

### Step 2: Inspect, search, and verify the thread before exporting
Once the video loads, the comment thread opens alongside the player. Before downloading anything, you can read the top comments, toggle **Top / Newest**, open nested replies in place, or search the loaded thread by keyword or username.

![TikExporter desktop comment thread showing native XLSX, CSV, and JSON format picker, 100 free/video quota, and privacy-blurred comments](../images/02-comment-exporter-ui.png)

### Step 3: Pick the right format (`XLSX`, `CSV`, or `JSON`) and export
Choose the format that matches where you will use the file:

| Format | Best for | Built-in safeguards |
| --- | --- | --- |
| **Excel (`.xlsx`)** *(Recommended for Excel users)* | Opening directly in Microsoft Excel or Google Sheets with zero import wizard | Header row frozen automatically; all four 19-digit ID columns locked as **explicit text strings** so Excel never rounds them; formula prefixes (`= + - @`) safely neutralized |
| **CSV (`.csv`)** | Quick imports into Airtable, Notion, Google Sheets, or lightweight scripts | Includes **UTF-8 BOM (`0xEF 0xBB 0xBF`)** so emoji and non-English names display cleanly; formula prefixes neutralized |
| **JSON (`.json`)** | Python (`pandas`), Node.js, n8n, or LLM analysis pipelines | Structured metadata (`total_reported`, `exported_rows`, `exported_at`) + all IDs kept strictly as strings |

Guests get **100 free comments per video (300 free rows/month)** with no signup, plus **500 free credits** if you sign in with Google. Re-downloading the same unlocked video across CSV, Excel, and JSON never consumes extra quota.

> **Want to inspect a real export first?** You can download a live 50-row public `@nasa` sample directly—no account needed:
> - Native Excel: [sample-comments.xlsx](https://tikexporter.com/sample-comments.xlsx)
> - UTF-8 BOM CSV: [sample-comments.csv](https://tikexporter.com/sample-comments.csv)
> - Structured JSON: [sample-comments.json](https://tikexporter.com/sample-comments.json)

---

## Inside the 11-column spreadsheet (and 4 copy-paste Excel / Sheets formulas)

Every CSV, `.xlsx`, and JSON file uses the exact same 11-column layout:

`comment_id` · `parent_comment_id` · `is_reply` · `video_id` · `username` · `nickname` · `user_id` · `text` · `likes` · `reply_count` · `created_at`

Once you open the `.xlsx` file in Excel or Google Sheets, drop these four formulas into a spare tab or helper column to get instant answers:

### 1. Measure reply depth (how conversational is this video?)
```excel
=COUNTIF(C2:C1201, 1) / COUNTA(A2:A1201)
```
Returns the exact share of rows that are nested replies (`is_reply = 1`). High-debate videos often exceed 35–50% replies.

### 2. Pull the original parent comment text next to every reply
Because `parent_comment_id` (Column B) and `comment_id` (Column A) stay intact as exact 19-digit strings, this lookup works reliably without `#N/A` rounding failures:
```excel
=IF(C2=1, IFERROR(INDEX($H$2:$H$1201, MATCH(B2, $A$2:$A$1201, 0)), ""), "")
```
Now you can read every reply right next to the exact comment it answered.

### 3. Filter buyer questions & purchase intent (Google Sheets)
```excel
=FILTER(A2:K1201, REGEXMATCH(LOWER(H2:H1201), "price|cost|where|buy|link|shipping|worth|\?"))
```
Instantly isolates every question and buying-intent comment from a 1,000-row export into a clean shortlist.

### 4. Pick a fair, auditable random giveaway winner
```excel
=INDEX(E2:E1001, RANDBETWEEN(1, COUNTA(E2:E1001)))
```
For extra transparency, filter `C:C = 0` (top-level entries only) and remove duplicate `user_id` (Column G) before running the draw so one person spamming 20 comments cannot game the giveaway.

---

## Real-world field test: 5 viral public videos (5,041 comments exported & verified)

A single 50-row sample proves a tool can generate a file—it does not prove how it behaves on real 1,000+ comment threads.

On **December 21, 2026**, we ran a live test across **5 verified public TikTok videos** (`@nasa` ×2, `@bbcnews`, `@nba`, and `@natgeo`), exporting **5,041 unique comments and nested replies** and programmatically inspecting every single cell of the generated `.xlsx` XML and CSV files.

![Reproducible benchmark across 5 public viral TikTok videos showing 5,041 exported comments, 100% nested reply linkage, 16,726 string IDs, and 144 neutralized formulas](../images/03-five-video-benchmark-chart.png)

| Public Video | TikTok Badge Count | Exported Unique Rows | Top-Level / Nested Replies | Parent-ID Join Rate | Non-ASCII / Emoji Rows | Formula Triggers Neutralized (`= + - @`) | Cold Fetch / Cached `.xlsx` | `.xlsx` String ID Cells (Numeric = 0) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `@nasa` (`7710449624397450509`) | 3,676 | **1,213** | 800 / 413 | **100%** (413/413) | 630 (51.9%) | **14 / 14** | 102.1s / 30ms | **4,052** (0 numeric) |
| `@bbcnews` (`7721331431292636438`) | 1,844 | **1,200** | 596 / 604 | **100%** (604/604) | 624 (52.0%) | **11 / 11** | 66.8s / 90ms | **4,204** (0 numeric) |
| `@nba` (`7104837938508336430`) | 1,386 | **1,125** | 849 / 276 | **100%** (276/276) | 474 (42.1%) | **37 / 37** | 70.4s / 91ms | **3,651** (0 numeric) |
| `@natgeo` (`7156710807215312174`) | 1,136 | **927** | 824 / 103 | **100%** (103/103) | 655 (70.7%) | **76 / 76** | 68.3s / 23ms | **2,884** (0 numeric) |
| `@nasa` (`7718139637323058445`) | 1,807 | **576** | 369 / 207 | **100%** (207/207) | 302 (52.4%) | **6 / 6** | 57.2s / 69ms | **1,935** (0 numeric) |
| **Total (5 videos)** | **9,849** | **5,041** | **3,438 / 1,603** | **100.0%** | **2,685 (53.3%)** | **144 / 144** | **57–102s / 14–165ms** | **16,726 (0 numeric, 0 scientific)** |

### Important honesty check: Why is "Exported Rows" lower than TikTok's badge count?
Look closely at the table above: on `@nba` (81.2%) and `@natgeo` (81.6%), public extraction retrieved over 80% of the badge count, whereas on `@nasa` (`7710449624397450509`), TikTok's public pagination surfaced `1,213` unique public rows out of the `3,676` displayed badge.

That gap happens across **all** no-login TikTok tools for three structural reasons:
1. **Deleted, spam-filtered, and creator-hidden comments** still stay counted inside TikTok's historical total badge even though TikTok stops returning them publicly.
2. **Public reply depth caps**: TikTok's public unauthenticated API surfaces top-level comments and initial reply pages cleanly, rather than every deeply nested sub-reply on mega-viral threads.
3. **Regional moderation**: Certain comments are hidden depending on viewer region or safety filters.

Be skeptical of any no-login tool claiming "100% of every historical comment ever posted on a video." A trustworthy export always reports both `total_reported` and `exported_rows` transparently.

---

## Honest tool comparison: Browser exporter vs. Chrome extensions vs. Apify

There is no single tool that wins every use case. Pick the one that fits your actual job:

| Approach | Example | Best when you need… | Pros | Trade-offs |
| --- | --- | --- | --- | --- |
| **No-login browser tool** | [TikExporter](https://tikexporter.com/tiktok-comment-exporter) | Fast, clean `.xlsx`/CSV/JSON on individual videos without installing anything | No TikTok login, no Chrome extension (works on work laptops), text-locked 19-digit IDs in `.xlsx`, one-time packs ($7.99 for 15K credits) or optional plans | Single-video workflow (not a scheduled 500-video crawler); limited to publicly accessible comments |
| **Chrome extensions** | CommentGrid, TTCommentExporter | Quick exports while browsing TikTok logged in on a personal laptop | Convenient right on the TikTok page | Requires installing a browser extension (often blocked by IT); often uses your logged-in TikTok session (rate-limit/account risk) |
| **Cloud scrapers / APIs** | Apify, custom Python | Scheduled bulk scraping across hundreds of URLs or automated pipelines | Multi-URL batches, webhooks, API automation | Requires actor setup, proxy tuning, and post-processing scripts to fix Excel ID formatting and formulas |

---

## Practical FAQ (real edge cases)

**1. Can I export comments from a private TikTok account or friends-only video?**
No. Browser-based no-login exporters only read publicly available TikTok pages. Private accounts, deleted comments, and videos with comments turned off cannot be exported.

**2. Why did my Excel sheet still show `7.71E+18` when I opened a CSV?**
Because Excel auto-converts long numeric strings whenever you double-click a `.csv` file. Download **native `.xlsx`** instead—every ID cell is explicitly tagged as text inside the workbook so double-clicking opens cleanly on both Windows and macOS.

**3. Will the TikTok creator know I exported their comments?**
No. TikTok does not send notifications for viewing or reading public comments, and no TikTok account is logged in during export.

**4. Do I need a monthly subscription for a one-off campaign or giveaway?**
No. Free guests get 100 comments/video (300/month), signing in with Google adds 500 free credits, and one-time credit packs ($7.99 for 15,000 credits / $13.99 for 45,000 credits) never expire.

**5. What if I also want the spoken video transcript alongside the comments for ChatGPT or Claude?**
Instead of manually copy-pasting both, use the companion [TikTok Transcript Generator & AI Bundle](https://tikexporter.com/tiktok-transcript-generator) to combine the timestamped transcript and top comments into a single ~3K–4K token Markdown or JSON file.

---

### Try it on your next TikTok thread
- Open the [TikTok Comment Exporter](https://tikexporter.com/tiktok-comment-exporter) (paste any public video link, test free up to 100 comments/video).
- Or verify the file structure immediately with the live `@nasa` [sample-comments.xlsx](https://tikexporter.com/sample-comments.xlsx).

---

*Next companion guide: [How to Bundle a TikTok Video Transcript + Top Comments Into One AI Research File (No Apify, No Python)](./tiktok-transcript-ai-bundle-guide.md)*
