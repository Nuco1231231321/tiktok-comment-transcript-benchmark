# TikExporter & 2026 TikTok Comment Exporter Benchmark (20 Public Videos, 13,484 Rows)

[![DOI](https://img.shields.io/badge/Zenodo%20DOI-10.5281%2Fzenodo.25618303-00318D)](https://zenodo.org/records/25618303)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

Reproducible 20-URL field benchmark, zero-dependency Python verifier ([`scripts/verify_export.py`](./scripts/verify_export.py)), and zero-PII aggregate dataset comparing **TikExporter** against **CommentsToSheets**, **TokSift**, **ZocialComment**, **ExportComments**, **TTCommentExporter**, and **Apify** (`clockworks/tiktok-comments-scraper`).

> **Disclosure & Privacy**: Published and maintained by the **TikExporter Engineering** team ([tikexporter.com](https://tikexporter.com)). To protect commenter privacy, this repository publishes **only** public institutional URLs (`@nasa`, `@bbcnews`, `@natgeo`, `@nba`, `@espn`, `@redbull`, `@unicef`), aggregate verification metrics, and the open-source verifier script — never bulk raw personal comments.

- **Full Interactive Benchmark Report**: https://tikexporter.com/benchmarks/tiktok-comment-exporter-2026
- **Zenodo Archival Record (CC-BY-4.0 / DOI)**: https://zenodo.org/records/25618303 (`10.5281/zenodo.25618303`)
- **Live Tools Tested**: [TikExporter Comment Exporter](https://tikexporter.com/tiktok-comment-exporter) · [TikExporter Transcript & AI Research Bundle](https://tikexporter.com/tiktok-transcript-generator)

---

## 1. Key Findings (Live Field Test — December 25, 2026)

![Same-Video Head-to-Head: Exported Rows and Nested Replies](./images/07-20-video-replies-comparison.png)

| Tool | Hands-On Tested | Truly No-Login File Download | Exported Rows / Nested Replies | 19-Digit IDs Truncated (`.xlsx`) | Unneutralized CSV Formula Cells (`= + - @`) | `/photo/` Post Support | Transcript + Comments Unified AI Bundle |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| **TikExporter** | `n=20` (19 live + 1 invalid; 1,500-row cap; guest free cap: 100/video) | **Yes** (CSV, `.xlsx`, JSON) | **13,484 rows / 3,903 replies (100.0% linked)** | **0 / 30,871** | **0 / 311** (100% neutralized) | **Yes** (`E1`: 59, `E2`: 1,500) | **Yes** (12/16 regular videos returned native captions) |
| **CommentsToSheets** | `n=9` (8 live × 3 formats + 1 invalid; free tier) | **Yes** (CSV, 10-sheet `.xlsx`, JSON) | 1,718 rows / **25 replies** (`0` replies on all 5 posts >300 comments) | **0 / 1,743** | **32 raw cells** (`Q2`: 19, `Q1`: 7, `M1`: 2, `L2`: 2, `E1`: 1, `E2`: 1) | **Yes** (`E1`: 59, `E2`: 306) | No |
| **TokSift** | `n=3` (`S1`, `M1`, `Q2`; free tier) | **0/3 failed** | `0` (all 3 returned *"Our system is at capacity. Please try again shortly."*) | N/A | N/A | N/A | No |
| **ZocialComment** | `n=3` (`S1`, `Q2`, `E1`; free 3/day) | **No** (blocks download behind mandatory *"Sign in with Google"* modal) | Free preview omits all replies (*"Replies not included"*; `E1`: 23 top-level only) | N/A (login gate) | N/A (login gate) | Preview only | No (comments-only MCP) |
| **ExportComments** | Pricing/UI verified (`n=0` files; CAPTCHA gated) | CAPTCHA + `.xlsx` only free (`.csv` `$30/3-day`, `.json` `$220/mo`) | Not downloaded (CAPTCHA) | N/A | N/A | Yes (stickers ZIP) | No |
| **TTCommentExporter** | CWS v2.4.3 verified (`n=0` files; Chrome ext) | Chrome/Edge extension (200 free; no JSON) | Not downloaded (extension) | N/A | N/A | N/A | No |
| **Apify** (`clockworks`) | Live `/pricing` verified (`n=0` files; account req.) | Account required (`$5`/mo free ≈ 4K rows at `$1.25/1K`; `$0.50/1K` needs `$999/mo`) | Not downloaded (account) | N/A | N/A | API | Separate Actor required |

![CSV Formula-Injection Safety and Effective Pricing Across 6 Tools](./images/08-formula-safety-and-cost-comparison.png)

### Honest Disclosure: Where Competitors Win & Our Own Edge-Case Bug

1. **Invalid/deleted video error handling (`E4`: `@nasa/video/7000000000000000001`)**: **CommentsToSheets won** with a clear message (*"We couldn't find that TikTok video..."*), whereas **TikExporter** returned an HTTP 200 header-only 0-row `.xlsx` (0 credits deducted, but worse UX — logged for fix).
2. **When NOT to choose TikExporter**:
   - Need scheduled multi-video API scraping pipelines? Use **Apify**.
   - Need a 10-tab pre-built Excel analytics workbook + live Google Sheets `=IMPORTDATA` for posts under 300 comments? Try **CommentsToSheets**.
   - Need TikTok comment stickers/photos packed into a ZIP? Use **ExportComments**.
   - Need multi-platform (10 networks) bulk 100-link comment export with direct Claude/ChatGPT MCP? Check **ZocialComment** (paid pass).
   - Need **no-login CSV + native `.xlsx` (19-digit IDs text-locked + 100% CSV formula neutralization) + JSON + 100%-linked nested replies + unified Transcript & Comments AI Research Bundle**? Use **TikExporter**.

---

## 2. Verify Any TikTok Comment Export Yourself (`verify_export.py`)

Zero third-party dependencies (pure Python 3 standard library). Inspects raw UTF-8 BOM bytes, nested JSON reply structures, CSV formula-injection prefixes (`=`, `+`, `-`, `@`), parent-child reply linkage, and raw OOXML worksheet cell types (`t="s"`/`t="inlineStr"` vs numeric `t="n"`) inside `.xlsx` workbooks:

```bash
python3 scripts/verify_export.py path/to/tiktok-comments.xlsx
python3 scripts/verify_export.py path/to/tiktok-comments.csv
python3 scripts/verify_export.py path/to/tiktok-comments.json
```

It supports column schemas from **TikExporter**, **CommentsToSheets** (`reply_to_comment_id`), **TokSift** (`parent_id`), **ExportComments**, **ZocialComment**, and **Apify**.

![Why raw TikTok CSV breaks in Excel vs. native text-locked .xlsx](./images/01-excel-csv-vs-xlsx-comparison.png)

---

## 3. Repository Structure & Downloadable Evidence (Zero PII)

| Path | Description |
| --- | --- |
| [`scripts/verify_export.py`](./scripts/verify_export.py) | Zero-dependency Python 3 verifier for CSV, OOXML `.xlsx`, and JSON exports |
| [`data/dataset-20-videos.json`](./data/dataset-20-videos.json) | 20 locked public institutional URLs across 5 buckets (Small, Medium, Large, Quality Stress, Edge/Failure) |
| [`data/benchmark-summary-2026-12-25.csv`](./data/benchmark-summary-2026-12-25.csv) | Machine-readable UTF-8 BOM summary of all 20 URLs (TikExporter vs CommentsToSheets) |
| [`data/benchmark-summary-2026-12-25.json`](./data/benchmark-summary-2026-12-25.json) | Full aggregate metrics including TokSift (0/3 capacity error) and ZocialComment (forced Google login) logs |
| [`data/benchmark-2026-12-21.json`](./data/benchmark-2026-12-21.json) | Earlier 5-video (5,041-row) single-tool baseline retained for historical continuity |
| [`guides/tiktok-comment-exporter-guide.md`](./guides/tiktok-comment-exporter-guide.md) | Illustrated guide to CSV vs `.xlsx` vs JSON exports & spreadsheet formulas |
| [`guides/tiktok-transcript-ai-bundle-guide.md`](./guides/tiktok-transcript-ai-bundle-guide.md) | Illustrated guide to Transcript + Top Comments AI Research Bundles for ChatGPT & Claude |

### Public Sample Files (No Account Required)

- Native `.xlsx` (50 rows, `@nasa`): https://tikexporter.com/sample-comments.xlsx
- UTF-8 BOM `.csv` (50 rows, `@nasa`): https://tikexporter.com/sample-comments.csv
- Structured `.json` (50 rows, `@nasa`): https://tikexporter.com/sample-comments.json
- AI Research Bundle `.md` (Transcript + Top Comments): https://tikexporter.com/sample-transcript-ai-bundle.md

![TikTok to AI single-file research workflow](./images/06-transcript-ai-bundle-workflow.png)

### Published Walkthroughs & Archival Citation

- **Dev.to (Comment Export Field Test)**: [How to Export TikTok Comments to Excel (.xlsx), CSV, or JSON Without Login (2026 Practical Guide)](https://dev.to/nuco_z_270906fb0e460592db/how-to-export-tiktok-comments-to-excel-xlsx-csv-or-json-without-login-2026-practical-guide--3h1h)
- **Dev.to (AI Research Bundle Guide)**: [How to Turn Any TikTok Video (Transcript + Top 100 Comments) Into One AI Research File in 60 Seconds](https://dev.to/nuco_z_270906fb0e460592db/how-to-turn-any-tiktok-video-transcript-top-100-comments-into-one-ai-research-file-in-60-seconds-532n)
- **Zenodo Archival DOI**: `10.5281/zenodo.25618303` — https://zenodo.org/records/25618303

## License

Published under the [MIT License](./LICENSE) for independent verification, citation, and reuse.
