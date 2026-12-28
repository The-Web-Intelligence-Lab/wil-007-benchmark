# WIL-007 Benchmark · Right amount, wrong cell?

[![Zenodo DOI 10.5281/zenodo.25729759](https://zenodo.org/badge/DOI/10.5281/zenodo.25729759.svg)](https://doi.org/10.5281/zenodo.25729759)
[![Release v1.0.0-rc.2](https://img.shields.io/badge/Release-v1.0.0--rc.2-254968)](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/releases/tag/v1.0.0-rc.2)
[![500 designs on Hugging Face](https://img.shields.io/badge/Hugging%20Face-500%20designs-FFD21E)](https://huggingface.co/datasets/The-Web-Intelligence-Lab/WIL-007)
[![Replay and rebuild workflow](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/actions/workflows/verify.yml/badge.svg)](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/actions/workflows/verify.yml)
[![Software and content licenses](https://img.shields.io/badge/License-Apache%202.0%20%2B%20CC%20BY%204.0-176F68)](LICENSING.md)
[![Author ORCID 0009-0009-5983-1152](https://img.shields.io/badge/ORCID-0009--0009--5983--1152-A6CE39)](https://orcid.org/0009-0009-5983-1152)

## What can a reviewer verify?

A reviewer asks for Central's closing amount. Two automated readers give **507.58 USD** and index **2**. The source says **3**. Where does that extra cell come from?

![Reconstructed Central row. A blank without a visible boundary sits between Prior and Closing in the source.](paper/figures/central.png)

In **42 of 50 synthetic reports with an unmarked blank**, the readers shared this index discrepancy while getting the amount right. In the other eight, their indices differed. The crop may be insufficient to determine the physical index. This observation alone cannot establish a financial mistake.

[Manuscript](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/releases/download/v1.0.0-rc.2/manuscript.pdf) · [Technical note](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/releases/download/v1.0.0-rc.2/technical-note.pdf) · [Résumé français](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/releases/download/v1.0.0-rc.2/summary-fr.pdf) · [Release and checksums](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/releases/tag/v1.0.0-rc.2)

## Quick start

Use CPython 3.12.16 from the repository root. No accounts, browser, model or additional packages are needed for the quick replay.

    python3 -B replay.py
    python3 -B benchmark/score_response.py benchmark/example.jsonl

Expect “Offline checks passed.” The second command accepts the amount, heading and row, rejects the column and reports zero joint matches for one submission. Change column 2 to 3 in a separate answer file to pass. The HTML row is equivalent to the following.

    <tr><td>Central</td><td>197.49</td><td></td><td>507.58</td></tr>

For your own extractor, give it only [the input packet](benchmark/blind/inputs.jsonl). Follow the [response contract](benchmark/README.md). For all 500 fixtures, use dataset/documents.jsonl and add --all to the scorer. Only 30 have browser records. Keys are public and separate. This is an exercise in attribution, unsuitable as a secret holdout.

## Dataset access

The [Hugging Face dataset](https://huggingface.co/datasets/The-Web-Intelligence-Lab/WIL-007) has four configurations sharing 500 synthetic identifiers. Inspect a row in the [viewer](https://huggingface.co/datasets/The-Web-Intelligence-Lab/WIL-007/viewer/documents/test) or run the following with Python and the `datasets` package. The flags let you recount the published decisions. The raw reader responses needed to regrade those decisions remain private.

```python
from datasets import load_dataset

repo = "The-Web-Intelligence-Lab/WIL-007"
documents = load_dataset(repo, "documents", split="test")
references = load_dataset(repo, "references", split="test")
image_keys = load_dataset(repo, "image-keys", split="test")
flags = load_dataset(repo, "flags", split="test")
assert all(len(t) == 500 for t in (documents, references, image_keys, flags))
hidden = [r for r in flags if r["stratum"] == 8]
assert len(hidden) == 50
assert sum(r["value_A"] and r["value_B"] and r["column_agree"]
           and not r["column_A"] and not r["column_B"] for r in hidden) == 42
```

## Reproduce the release

Download the [packaged source](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/releases/download/v1.0.0-rc.2/WIL-007-v1.0.0-rc.2.zip) and verify it against [SHA256SUMS](https://github.com/The-Web-Intelligence-Lab/wil-007-benchmark/releases/download/v1.0.0-rc.2/SHA256SUMS). The SHA-256 of that manifest is `b7ade16d32cafe43d1799f82cec4f82920aaf861ce2e030d95112ac877c32259`. The documentation on main can evolve. The tag and the attached files identify the original candidate. See [offline instructions](docs/reproducibility.md) for rebuilding the PDFs and checking the figures.

## Methods, results and limitations

| Evidence | Units | What can be reproduced |
|---|---|---|
| Machine readings | 500 synthetic documents | Recount [per-document flags](dataset/README.md) in ten strata |
| Browsers v2 | 30 of those documents, 240 records | Replay serialized traces and mutations |
| Historical v1 | Six other documents, 48 records | Replay the literal check |
| Prospective FX | 105 questions, 12 publishers | Recompute paired estimates. INCONCLUSIVE |
| Exploratory FX | 223 questions, 25 boards | Recompute separately, including nine reversals |

OCR recovered 300 normalized amounts and the local visual model recovered 453. They agreed numerically 264 times. No human annotation was collected. Four engines passed the complete checks for the 120 original serializations. The 120 simplified serializations retained the number after context had already been removed. The other 470 HTML pairs were generated after closure for distribution. No engine ranking follows.

The prospective FX comparison yielded 103 joint matches for M4 and 50 for M0 out of 105. The equal-publisher gain was 48.96 percentage points (descriptive 95% interval 36.46 to 61.46). Only 12 of 20 required publishers qualified. The verdict remains **INCONCLUSIVE**. The additional 223 questions belong to a separate exploratory analysis.

[Method](docs/methodology.md) · [Data card](docs/data-card.md) · [Limitations](docs/limitations.md) · [Evidence map](docs/claims.json)

## Citation

NDJANA MENGUE, J. D. (2026). WIL-007 Benchmark: Evidence Attribution in Financial Tables Across Browser Engines and Automated Readers (Version v1.0.0-rc.2) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25729759

Use the [version DOI](https://doi.org/10.5281/zenodo.25729759) for this [archived software release](https://zenodo.org/records/25729759). The concept DOI `10.5281/zenodo.25729758` groups versions. The manuscript is a separate unpublished work.

[CITATION.cff](CITATION.cff) · [Software and manuscript BibTeX](CITATION.bib)

## Licensing

Apache-2.0 applies to original software. CC BY 4.0 applies to the manuscript, documentation, figures, synthetic fixtures, keys and eligible derived research data. See LICENSING.md for scope. Third-party materials retain their own terms. See the [rights map](LICENSING.md) and [contribution guidelines](CONTRIBUTING.md).

## Author and laboratory

[Jerry Davis NDJANA MENGUE](https://orcid.org/0009-0009-5983-1152), Founder and Independent Researcher, [The Web Intelligence Lab](https://github.com/The-Web-Intelligence-Lab), Cameroon.

Jerry Davis NDJANA MENGUE is the sole author. Codex and Astra assisted with research and engineering. The author is a Context.dev ambassador and contributed fixes and documentation to Blood Browser. Context.dev provided acquisition infrastructure and InstaBox provided computing capacity. No sponsorship or editorial role is inferred.
