# Test a response

Each line in blind/inputs.jsonl supplies an id, a question and original HTML. Read the markup as data. Use only that file in the extractor environment. Keep the response separate. For each submitted ID write one UTF-8 JSON object on its own line.

    {"id":"3f8634a8c5f66ed8","status":"answer","raw_value":"507.58","row":1,"column":3,"header_path":["Closing"]}

For unsupported positions use a null column. A complete abstention contains just id and status "abstain". Body rows and physical columns start at zero. Count label and empty cells. Return the signed number before scaling, with two fractional digits. Use the full header path from top to bottom. See response.schema.json. Use integer tokens for indices. Unknown or duplicate IDs and malformed answers fail the batch.

    python3 -B benchmark/score_response.py my-answers.jsonl

For the answer above, expect submitted 1, omitted 29 and joint 1. Submissions are counted even when abstaining. Unknown columns cannot pass joint. The exercise checks normalized amount, row, column and header only. It was added after closure. It does not replicate the eight-field image test or the trace scorer.

The historical record schema is schema.json. data/docs.json and data/keys.json are the paired fixtures and key. data/rows.json holds the synthetic traces. The v1 scorer and test are unchanged, with a reduced file manifest excluding the guest probe. Expected tables and per-trace outcomes are in expected. Distribution tests exercise malformed inputs, omissions, a sign change, a value change, labels, paths, a blank separator, abstention, duplicate IDs and corrupted bytes.

## Expand to 500 designs

Read question and original from [documents.jsonl](../dataset/documents.jsonl). Keep references, flags and simple away from the extractor. Use the same answer format and run the following.

    python3 -B benchmark/score_response.py --all my-answers.jsonl

One answer now leaves 499 omitted. A successful four-field comparison is a new response check. It cannot establish what a historical reader returned. No additional browser runs were performed.
