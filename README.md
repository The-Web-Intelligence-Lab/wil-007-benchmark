# WIL-007 · Right amount, wrong cell?

A reviewer asks for Central's closing amount. Two automated readers give **507.58 USD** and index **2**. The source says **3**. Where does that extra cell come from?

![Reconstructed Central row. A blank without a visible boundary sits between Prior and Closing in the source.](paper/figures/central.png)

In **42 of 50 synthetic reports with an unmarked blank**, the readers shared this index discrepancy while getting the amount right. In the other eight, their indices differed. The crop may be insufficient to determine the physical index. This observation alone cannot establish a financial mistake.

## Try it offline

Use CPython 3.12.16 from the repository root. No accounts, browser, model or additional packages are needed for the quick replay.

    python3 -B replay.py
    python3 -B benchmark/score_response.py benchmark/example.jsonl

Expect “Offline checks passed.” The second command accepts the amount, heading and row, rejects the column and reports zero joint matches for one submission. Change column 2 to 3 in a separate answer file to pass. The HTML row is equivalent to the following.

    <tr><td>Central</td><td>197.49</td><td></td><td>507.58</td></tr>

For your own extractor, give it only [the input packet](benchmark/blind/inputs.jsonl). Follow the [response contract](benchmark/README.md). For all 500 fixtures, use dataset/documents.jsonl and add --all to the scorer. Only 30 have browser records. Keys are public and separate. This is an exercise in attribution, unsuitable as a secret holdout.

| Evidence | Units | What can be reproduced |
|---|---|---|
| Machine readings | 500 synthetic documents | Recount [per-document flags](dataset/README.md) in ten strata |
| Browsers v2 | 30 of those documents, 240 records | Replay serialized traces and mutations |
| Historical v1 | Six other documents, 48 records | Replay the literal check |
| Prospective FX | 105 questions, 12 publishers | Recompute paired estimates. INCONCLUSIVE |
| Exploratory FX | 223 questions, 25 boards | Recompute separately, including nine reversals |

Read the [paper](paper/manuscript.md), [technical note](paper/technical-note.md), [résumé français](paper/summary-fr.md), [method](docs/methodology.md), [data card](docs/data-card.md), [limits](docs/limitations.md) and [build instructions](docs/reproducibility.md). [Claim map](docs/claims.json) records the evidence boundary.

Cite Jerry Davis NDJANA MENGUE, *WIL-007 Benchmark*, 1.0.0-rc.2, using [CFF](CITATION.cff) or [BibTeX](CITATION.bib). Preprint in preparation. Original software uses Apache-2.0 and original content uses CC-BY-4.0 subject to the [rights map](LICENSING.md). See [contributing](CONTRIBUTING.md).
