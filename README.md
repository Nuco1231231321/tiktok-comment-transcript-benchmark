# TikTok Comment Export & Transcript Field Benchmark (5,041 Public Comments)

Reproducible field test, raw verification data, and illustrated user guides for exporting public TikTok comments (`.xlsx`, `.csv`, `.json`) and turning TikTok video transcripts + top comments into single-file AI research bundles for ChatGPT, Claude, and Gemini — with **no TikTok login** and **no Chrome extension**.

![Why raw TikTok CSV breaks in Excel vs. native text-locked .xlsx](./images/01-excel-csv-vs-xlsx-comparison.png)

## Published Illustrated Walkthroughs (Dev.to)

- **[How to Export TikTok Comments to Excel (.xlsx), CSV, or JSON Without Login (2026 Practical Guide + 5,041-Comment Field Test)](https://dev.to/nuco_z_270906fb0e460592db/how-to-export-tiktok-comments-to-excel-xlsx-csv-or-json-without-login-2026-practical-guide--3h1h)**
- **[How to Turn Any TikTok Video (Transcript + Top 100 Comments) Into One AI Research File in 60 Seconds](https://dev.to/nuco_z_270906fb0e460592db/how-to-turn-any-tiktok-video-transcript-top-100-comments-into-one-ai-research-file-in-60-seconds-532n)**

## Illustrated User Guides

- **[How to Export TikTok Comments to Excel (.xlsx), CSV, or JSON Without Login](./guides/tiktok-comment-exporter-guide.md)** — Covers the 3 classic Excel CSV pitfalls, 4 copy-paste Excel/Google Sheets formulas, transparent badge-vs-exported-row numbers, and an honest tool comparison.
- **[How to Turn Any TikTok Video (Transcript + Top 100 Comments) Into One AI Research File](./guides/tiktok-transcript-ai-bundle-guide.md)** — Covers TXT/SRT/VTT/Markdown/JSON format selection, why 60% of videos fail caption-only tools, and 5 copy-paste prompts for ChatGPT & Claude.

## Live Tools & Public Sample Files Tested

- **TikTok Comment Exporter**: https://tikexporter.com/tiktok-comment-exporter
- **TikTok Transcript Generator & AI Bundle**: https://tikexporter.com/tiktok-transcript-generator
- **Live 50-row `@nasa` sample files (no account required)**:
  - Native `.xlsx`: https://tikexporter.com/sample-comments.xlsx
  - UTF-8 BOM `.csv`: https://tikexporter.com/sample-comments.csv
  - Structured `.json`: https://tikexporter.com/sample-comments.json
  - AI Research Bundle `.md`: https://tikexporter.com/sample-transcript-ai-bundle.md

---

## 5-Video Live Field Test Summary (December 21, 2026)

Full raw verification JSON: [`data/benchmark-2026-12-21.json`](./data/benchmark-2026-12-21.json)

![5-Video 5,041-row TikTok Comment Export Benchmark](./images/03-five-video-benchmark-chart.png)

| Public Video | TikTok Badge Count | Exported Unique Rows | Top-Level / Nested Replies | Parent-ID Join Rate | Non-ASCII / Emoji Rows | Formulas Neutralized (`= + - @`) | `.xlsx` String ID Cells (Numeric = 0) | Native Captions | AI Bundle (`.md`, Top 100) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| `@nasa` (`7710449624397450509`) | 3,676 | **1,213** | 800 / 413 | **100%** (413/413) | 630 (51.9%) | **14 / 14** | **4,052** (0 numeric) | None (Whisper fallback) | 9.8 KB (~2,424 tokens) |
| `@bbcnews` (`7721331431292636438`) | 1,844 | **1,200** | 596 / 604 | **100%** (604/604) | 624 (52.0%) | **11 / 11** | **4,204** (0 numeric) | Yes (`eng-US`, 224 words) | 11.5 KB (~2,824 tokens) |
| `@nba` (`7104837938508336430`) | 1,386 | **1,125** | 849 / 276 | **100%** (276/276) | 474 (42.1%) | **37 / 37** | **3,651** (0 numeric) | None (Whisper fallback) | 8.5 KB (~2,077 tokens) |
| `@natgeo` (`7156710807215312174`) | 1,136 | **927** | 824 / 103 | **100%** (103/103) | 655 (70.7%) | **76 / 76** | **2,884** (0 numeric) | None (Whisper fallback) | 10.3 KB (~2,227 tokens) |
| `@nasa` (`7718139637323058445`) | 1,807 | **576** | 369 / 207 | **100%** (207/207) | 302 (52.4%) | **6 / 6** | **1,935** (0 numeric) | Yes (`eng-US`, 313 words) | 16.8 KB (~4,134 tokens) |
| **Total (5 videos)** | **9,849** | **5,041** | **3,438 / 1,603** | **100.0%** | **2,685 (53.3%)** | **144 / 144** | **16,726 (0 numeric)** | **2 / 5 (40%)** | **~2.1K–4.1K tokens** |

### Key Verified Findings

1. **Zero 19-digit ID corruption in `.xlsx`**: Every `comment_id`, `parent_comment_id`, `video_id`, and `user_id` cell (`16,726 / 16,726`) is stored as an explicit OOXML string cell (`t="inlineStr"` / `t="s"`), with `0` numeric or scientific-notation cells.
2. **100% nested reply linkage**: Every single exported reply (`1,603 / 1,603`) maps to a valid exported parent `comment_id` in the same workbook.
3. **100% spreadsheet formula neutralization**: `144 / 144` comments starting with `=`, `+`, `-`, or `@` (up to `8.2%` of all rows on `@natgeo`) were neutralized before Excel/Sheets ingestion.
4. **Transparent public pagination boundary**: Public unauthenticated exports return publicly visible top-level comments and replies rather than deleted, spam-filtered, or creator-hidden comments still counted in TikTok's historical badge.
5. **60% of tested viral videos lacked native TikTok captions**: Caption-only tools fail on 3 of the 5 threads; on-demand Whisper audio fallback or comment-only AI bundles bridge the gap.

![TikTok to AI single-file research workflow](./images/06-transcript-ai-bundle-workflow.png)

## License

Data and guides in this repository are published under the [MIT License](https://opensource.org/licenses/MIT) for independent verification and reuse.
