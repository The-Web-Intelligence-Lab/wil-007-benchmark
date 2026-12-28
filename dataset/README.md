---
license: cc-by-4.0
language:
- en
configs:
- config_name: documents
  default: true
  data_files:
  - split: test
    path: documents.jsonl
- config_name: references
  data_files:
  - split: test
    path: references.jsonl
- config_name: image-keys
  data_files:
  - split: test
    path: image-keys.jsonl
- config_name: flags
  data_files:
  - split: test
    path: flags.jsonl
---
# WIL-007 synthetic settlement reports

When a row contains an unmarked gap, the third visible item can occupy the fourth source cell. These 500 fictitious reports let you check an extracted amount and its source separately. All answers are open. Use this single split for diagnostics. It offers no hidden test set or estimate of real-world prevalence.

## Read one report

Each UTF-8 JSON line is one report. Join on id, a deterministic synthetic identifier from seed 707. Pass question and original to an extractor. The simple field is a separate reduction of the same HTML, with context removed. Only the first 30 designs have recorded browser observations. The other 470 HTML pairs were generated for distribution after closure. All 500 designs were used for the separate image study. No pilot is included.

In references, row indexes the body and column counts every cell including labels and blanks, both from zero. Read rows[row][column] to recover value. The path gives the heading hierarchy. Headings in head, title, meta, note, currency, unit and date describe the design. Amounts are printed strings before scaling. Strata 0 through 9 cycle in order, 50 each. They cover ruled rows, Unicode minus, parentheses, repeated amounts, bordered blank, comma decimals, grouped heading, small type with minus, unmarked blank and reordered columns.

Join image-keys to references to reconstruct each complete design key. Clip gives the crop in the 1080 by 680 frame. Box locates the target cell within that crop. Both use x, y, width, height in pixels from top left. Full and crop are SHA-256 digests of historical PNG bytes. A match confirms byte identity. A mismatch alone cannot distinguish encoding, rendering and content changes.

## Recount a decision

In flags, A denotes the primary OCR pipeline and B the local vision reader. A_answer and B_answer require usable numbers and eligible status. Both indicates dual coverage. Suffixes _A and _B on raw, value, sign, currency, date, multiplier, header, column, label and row indicate matches to the key. Raw compares the trimmed string, value the normalized number. Joint requires coverage and matches on value, currency, multiplier, date, header, column, label and row. Box requires a valid crop rectangle centered in the target with at most twice its area. Cited combines joint and box.

The _agree fields compare nonmissing normalized answers across readers. Joint agreement also requires dual coverage. Abstain reports A's explicit abstention, region counts B's literal Region header string and invalid marks unparseable B outputs. A2_B1 and A2_B2 flag the two observed index pairs in stratum 8 only. Count value_agree and column_agree with column_A false to find shared amounts with a shared wrong index. These indicators support recounting and subgroup analysis. They cannot independently establish whether the historical responses were graded correctly.

The source package includes the adapted WIL generator and a four-field response scorer. No images, fonts, raw answers, personal identifiers, financial source pages or model weights are distributed. Visible order can be insufficient to identify a physical index. These data do not measure human judgments.

Credit Jerry Davis NDJANA MENGUE, The Web Intelligence Lab, WIL-007 Benchmark v1.0.0-rc.2, synthetic reports. Original data and writing are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent rights apply. Indicate modifications. Software in the companion source package uses Apache-2.0.
