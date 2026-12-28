# Right Amount, Wrong Cell? Evidence Attribution in Financial Tables Across Browser Engines and Automated Readers

> Jerry Davis NDJANA MENGUE    /    The Web Intelligence Lab
> Preprint in preparation    /    WIL-007    /    v1.0.0-rc.2

## Abstract

A reviewer asks for the closing amount for Central. Two automated readers return 507.58 USD at index 2. The source places that amount at index 3. A blank cell has no visible boundary. Which coordinate can an image support?

We address this question through three separate comparisons. In 42 of 50 authored images with an unmarked empty column, the readers agreed on the correct amount and the same index inconsistent with the source. Both found every amount in this stratum. Without a visible boundary, multiple source grids can explain the pixels. The discrepancy alone establishes neither a semantic mistake nor a wrong financial decision.

Across all 500 synthetic documents, raw optical character recognition (OCR) recovered 300 normalized amounts and a local vision model recovered 453. The model supplied no complete target header path. Four browser engines preserved the target and surrounding context in all 120 original serializations of 30 of these documents. In 120 simplified serializations the numbers survived, although the transformation had removed context before rendering.

Separately, on 105 prospective exchange-rate questions from 12 publishers, a rule using the supplied column qualifier achieved 103 joint amount-and-location matches against 50 for a first-number rule. The equal-publisher gain was 48.96 percentage points (descriptive 95% interval 36.46 to 61.46). The internal minimum of 20 independent publishers was missed. The prospective verdict is INCONCLUSIVE.

## Contribution

We separate the visible sequence, physical source index and semantic field. We release an offline exercise that lets a reader alter a location or heading while holding the number fixed. We report which comparisons can be checked from traces, which can be recounted from derived measurements and which require restricted evidence. No human annotation or new model training is involved.

---

# What counts as the same cell?

![Reconstruction of Central with and without the source boundary](figures/central.png)

> Figure 1. Reconstruction of one row, with zero-based indices. The top panel selects the text visible in the crop. The lower panel adds boundaries from the authored structure. The shaded cell contains no text. The model's header answer was the report title, even though its amount matched. This is a diagram, not a screenshot. [E]

The value sits under Closing. It is third among visible entries and fourth among source cells. A three-cell row with extra padding can put its words at the same coordinates as a four-cell row with an unruled blank. This identification argument is an illustration outside the sample. It explains why a visual reader may reasonably leave the source index unknown.

## Three questions for a reviewer

Did the amount survive? Does it still answer the requested question? Can the observation justify the cited position? In this row the amount alone cannot settle the last question. In rows with repeated amounts it may not even settle the second.

---

# Related work

## What does a blank represent?

Smock, Pesala and Abraham [3, sections 3-5] distinguish table detection, structure recognition and functional analysis. Their PubTables-1M annotations align XML with PDF text. A text box needs characters. A grid cell has a location even when empty, because row and column extents intersect. The resource already provides boxes for blank cells and labels for projected row headers. Its evaluation distinguishes topology, content and location.

Their Figure 3 shows a different source of ambiguity. A single logical header can be split across several markup cells without changing its appearance. These extra blanks can teach incompatible structures for the same header. Algorithm 1 splits blank spans into grid cells, extends header labels and merges selected neighbors. For example, vertically adjacent column headers spanning the same columns can be merged. A projected row header can be restored across a row. The rules rely on assumptions about header trees and the source collection.

Our index counts authored cells, including a deliberate empty slot in a body row. It is an ordinal in the source, distinct from a pixel coordinate and from a logical key such as Closing. We retain that slot when scoring. Treating it as an oversegmented header would change the question. In Central, a reader could identify Closing while lacking evidence for how many cells precede it. Our comparison measures agreement against this fixed design under limited observation. It supplies neither a canonicalization algorithm nor an evaluation of whole-table recognition.

## From questions to citations

Pasupat and Liang [4] study compositional questions over semi-structured tables. TAPAS [1] predicts selected cells and aggregation operations. FinQA [5] supplies reasoning programs over financial reports. TAT-QA [6] joins numerical reasoning with textual and tabular evidence. FinanceBench [2] pairs financial questions with supporting evidence. WIL-007 narrows the task to a specified lookup. Repeated amounts let a source assignment change while the numerical answer stays fixed.

ALCE [7] evaluates generated answers with citations. Our support check concerns a much smaller unit. A report can contain the quoted amount twice. Returning the report or even matching its number leaves open which row, header path and physical index the observation supports.

---

# Related work continued

## What reaches a web agent?

WebSRC [8] uses questions about web pages to test structural reading. Berkane and colleagues [9] study the broader process of collecting research data across the web with human oversight. Our browser comparison starts after page selection. We know which contextual fields are present in the authored input and which were removed before serialization. A faithful serialization of a reduced table can preserve every digit while leaving a reviewer unable to check units or date.

VisualWebArena [13] evaluates agents carrying out visually grounded web tasks. A11y-Compressor [14] transforms accessibility trees, reducing redundancy and reconstructing structure, and measures token use and task success on OSWorld. These are important goals when an agent has a limited context window. A separate diagnostic is possible before an action is taken. Given the emitted observation, which parts of a particular citation can still be checked?

We score static records and use controlled changes to the value, heading or coordinate to test the scorer. The simplified markup was constructed upstream. Its missing context cannot be attributed to a browser or used to estimate the effect of a specific compression method. We measure no downstream agent success.

## When the observation is an image

WildDoc [10] tests document understanding under natural imaging conditions. DocOwl2 [11] compresses high-resolution visual features for multi-page reading. TRACE [12] follows physical adjacency and semantic links to retrieve connected evidence. Each addresses a way in which access to visual information affects question answering.

Here the two readers receive the same designed crop, including the date and units. Losing a boundary can leave more than one source grid consistent with that crop even at full resolution. The public keys make the authored grid checkable. The outcome flags let a reader count how often the two readers share a discrepancy. A flag alone cannot establish what either reader saw or why it chose a column.

## Scope of comparison

The browser records and the drawings share designs but have different rendering paths. The prospective exchange-rate check uses separate sources and a supplied qualifier. None of the benchmarks or models cited here was rerun. Their scores have different units and denominators.

---

# Reading the image

## Sample and separation   [V]

We authored 500 distinct reports with 500 distinct body matrices and crops. A document contributes one question instance, two automated readings and one pair. Only six question strings and four header configurations recur. Ten strata of 50 vary rules, negative signs, parentheses, equal adjacent amounts, marked or unmarked blanks, comma decimals, nested headers, smaller type and alternate column order. They share a generator. A disjoint pilot is excluded.

Pillow drew 1080 by 680 frames using Arial. Both processes saw the same 980 by 580 crop starting at (50, 50), including date, units and notes. Reference review compared the authored keys to the cells and verified pixel identity between each supplied crop and the corresponding frame region. The images were drawn separately from the browser runs. Their agreement cannot establish browser rendering fidelity.

A used Tesseract 5.5.3 in English, layout mode 6. A geometric interpreter intersected the requested row with Closing using word boxes and detected rules. With no vertical rules it could count visible headings. We retain the raw primary pass. A pilot-informed line removal variant belongs to the earlier sensitivity analysis and is excluded here.

B used Apple's SystemLanguageModel.default on macOS 27.2.1. The Swift reader decoded each supplied image, attached it to a neutral prompt and opened a fresh session in a separate process with network denied. Decoding was greedy with a 350-token limit. The system alias does not pin weights. Neither process received the markup, reference or other response. Both depend on the same pixels and design. Nothing here constitutes double human annotation.

## Measures

Coverage counts usable normalized numbers. Decimal comparison retains sign, treats a comma as a decimal mark and parentheses as negative. A field can match without a complete answer. Joint success requires amount, currency, multiplier, effective date, row label, full header path, body row and physical column. Missing fields fail. Numeric agreement requires two equal non-null normalized amounts. Joint agreement requires two answers matching each other on all eight fields.

The reference records the design. In an unmarked gap an index mismatch against it can be measured even when the correct physical index cannot be established from the supplied evidence. We leave that visual question unresolved.

---

# When both readers agree

|Measure|A, raw OCR|B, local model|
|---|---|---|
|Usable number|300 / 500|477 / 500|
|Correct number|300 / 500|453 / 500|
|Wrong number|0 / 500|24 / 500|
|Physical column|250 / 500|247 / 500|
|Full header path|300 / 500|0 / 500|
|All eight fields|250 / 500|0 / 500|

> Table 1. Counts against design on all 500 authored images. Each row is a separate measure. These are repeated layouts, so the table does not estimate performance on naturally occurring documents. [V]

A abstained 200 times. B returned eight unusable JSON records and 15 nominal successes without a usable normalized number. We counted numbers even where the accompanying explanation expressed uncertainty. B supplied Region as its header path 438 times. The full-path requirement alone forced its joint total to zero. This is partly a response-format and interpretation problem. Its numeric results tell a different story.

Of 282 pairs with usable numbers, 264 agreed and 18 differed. The remaining 218 pairs lacked at least one number. No pair agreed on all eight fields. All 500 pairs therefore entered automated comparison with the design. These checks locate mismatches. They are not 500 independent expert judgments.

With no complete agreement to sample, an exploratory audit sorted numerical agreements within each stratum by the SHA-256 of the string 707 followed by the opaque ID. Taking 10% rounded up per stratum yielded 27 already checked pairs. The selection cannot validate the unseen physical boundaries. There were zero human annotations.

## The unmarked separator   [E]

In these 50 cases alone, both readers found the correct number 50 times. Neither supplied physical index 3 in any case. A always gave 2. B gave 2 on 42 cases and 1 on eight. Thus 42/50 shared the same index discrepancy, and the other eight differed from each other and from the source. Index 2 can describe the visible order in this stratum. Index 1 cannot be explained by that convention alone. We cannot infer the model's reasoning.

---

# Preserving a table in a browser

## Matched controls   [B]

The historical v1 check compared a literal at a known position across six other documents, two variants and four engines (48 observations). Mutating 65.20 to 65.21 failed. Changing Closing to Other or Central to West left the number at the expected position and passed. In the v2 mutation tests, the same Closing substitution fails the semantic check on the new fixtures. These are controlled mutations, separate from observed engine returns.

For v2 we took the first three documents per stratum in generator order. Each of the 30 documents appears in both variants for all engines. The 240 records are paired measurements. A serializer can preserve a simplified input exactly while missing information from the original.

|Engine|Version|Full checks|Simple amount|
|---|---|---|---|
|Blood Browser|0.1.6|30 / 30|30 / 30|
|Chromium|154.0.8037.57|30 / 30|30 / 30|
|Firefox|162.0.1|30 / 30|30 / 30|
|Lightpanda|1.0.11|30 / 30|30 / 30|

> Table 2. Full checks apply to originals. The simplified input omits title, effective date, currency, multiplier, note and explicit row groups before any engine receives it. Full verification is unavailable in all 120 simplified returns. This loss belongs to the input transformation.

We checked printed and normalized values, cell tags, blank mask, spans and groups relative to the supplied variant, series and header path, context and a locator bound to the input and trace. The scorer constructs the locator from the key. It tests consistency at a known location. It does not show independent evidence retrieval. An independent XPath check selected rows and columns by labels, compared cell matrices and inspected metadata on all 240 traces.

All original checks passed, a ceiling on simple static examples. Equal amounts can mask a field swap. A text match in an accessibility snapshot cannot by itself establish a location. Command-line tools launched per request while the other adapters reused pages. We draw no general ranking of engines, speed or memory usage.

---

# A separate prospective check

## Eligibility and internal registration   [F]

On 28 December 2026 the internal plan was committed at 14:13:39 UTC. The first discovery reservation followed at 14:14:04. The image pilot clarification and OCR sensitivity amendment came later. The FX admission manifest was frozen at 14:52:40, before scoring. These are internal records with no independent time certification.

One named search per institution covered 270 names in 79 jurisdiction labels. We attempted 224 pages for 208 institutions, allowing one alternative. The other 62 lacked an accepted new official URL. Among attempted institutions, 18 were unavailable, five ended partial, 140 lacked a usable rectangle and eight had other exclusions. We retained 12 primary publishers with 12 distinct header signatures and 25 separate exploratory boards.

We required dated official quotations, an interpretable rate basis and unique series and headers. We checked historical overlap, affiliations, mirrors, repeated headers and shared rates. Different signatures cannot rule out shared upstream feeds. Accessible English or French search results and regular positive-decimal grids are selective. Prior prepared grids are outside this comparison.

## Rules and information supplied

Both rules receive captured Markdown, question text, exact series, column qualifier and language. Both normalize case, whitespace and selected dash variants. They parse pipe rows in order, treating the first line of each contiguous run as the header. Both rank by maximum word overlap with the series in any cell, retaining source order on ties.

M0 takes the first ranked row. It skips the series and cells beyond the header width and returns the first parseable number. M4 keeps rows with an exact normalized series cell and considers the requested header only. Missing hits, conflicting values or an unusable candidate lead to non-answer. Otherwise it returns the first matching value. Neither method infers the qualifier from the question. The contrast changes both selection and use of available information.

The reference takes up to five qualifying rows of the first eligible grid, selecting the first and last eligible numeric positions once each. Five primary targets are unit fields. No conversion is performed. A success requires decimal equality and the first evidence record's header line, row line and zero-based column. Abstentions fail. The supplement gives the executable logic in pseudocode.

---

# Field selection and its limits

|Primary FX|First number, M0|Qualified, M4|
|---|---|---|
|Answered|103 / 105|103 / 105|
|Joint success|50 / 105|103 / 105|
|Wrong amount|53 / 105|0 / 105|
|Abstained|2 / 105|2 / 105|

> Table 3. Only the 12 primary publishers. For M4 there were 53 wins, no losses and 52 ties. Neither method returned a correct number with the wrong location in this population. [F]

Both rules missed the same two questions. A single-cell section heading immediately preceded the Bangladesh Bank grid. The frozen scan retained it as the header, leaving no eligible field at the required position. This is a parser limitation. We kept both failures.

The raw question gain was 53/105 or 50.48 percentage points. Giving every publisher equal weight produced 48.96 points. We sorted publisher identifiers as strings and sampled 12 whole groups with replacement for each of 5,000 draws via Python Random(707).choices. The 125th and 4,875th ordered means gave a descriptive 95% interval of 36.46 to 61.46 points. Resampling cannot represent missing publishers or resolve common feeds.

The internal rule required 20 independent publishers, ten templates, at least five points of gain and a strictly positive lower endpoint. The group minimum was missed by eight. The verdict is INCONCLUSIVE. Neither the interval nor zero observed reversals establishes safe substitution.

## Exploratory only   [D]

Among 223 prompts from 25 boards with uncertain scope or reference quality, M0 answered 220 and achieved 113 joint successes. M4 answered 195 and achieved 195. M4 won 91, lost nine and tied 123. In those nine reversals conflicting evidence withheld an answer that M0 got right. This trade-off cautions against choosing a rule on conditional accuracy alone. We never pooled these observations with the primary set.

## Discussion

A missing source boundary, deliberately removed context and a header parsing failure have different causes. Their shared practical lesson is to label the coordinate system and retain the document version. When the evidence is insufficient, an unknown position can be the most useful response.

---

# Scope, access and declarations

## Conclusion

A correct number can accompany an unsupported source index. The 42/50 finding is limited to one designed invisible-gap stratum. It cannot establish financial harm or the prevalence of such gaps. A small static browser sample cannot predict behavior on complex live pages. The prospective FX decision remains INCONCLUSIVE. The experiments do not identify a common causal mechanism.

## Code and data

The companion WIL-007 benchmark contains authored HTML, frozen synthetic serialization records, the original scorers, negative tests, an external-response exercise, grouped paired outcomes and machine-reading counts by stratum. All 500 synthetic designs, questions, logical keys and individual Boolean outcomes are available. Readers can regenerate the fixtures, recount outcomes by document and score their own four-field answers. Only the first 30 designs have browser traces. FX replay starts with group counts. Readers cannot independently rerun private acquisition, regrade the visual responses or audit the original institutional references from these files. The supporting captures, raw reader responses and institutional documents remain restricted. The illustrated case is reconstructed.

## Contributions, resources and interests

Jerry Davis NDJANA MENGUE defined the question and authorized the design and resources. Codex assisted with implementation, execution, checks, analysis and drafting. The automated readers are described in the methods. The author is responsible for review and interpretation. No independent peer review is claimed.

The author is a Context.dev ambassador and contributed fixes and documentation to Blood Browser. Context.dev provided the acquisition interface. The study used existing service credits, local computing and InstaBox capacity. The evidence does not establish who purchased or allocated those credits. No provider sponsorship, editorial role or institutional funding is inferred. The benchmark has no dependency on those accounts.

---

# References

[1] Herzig, J., Nowak, P. K., Müller, T., Piccinno, F. and Eisenschlos, J. M. (2020). TAPAS: Weakly Supervised Table Parsing via Pre-training. ACL. DOI 10.18653/v1/2020.acl-main.398.
> https://arxiv.org/abs/2004.02349

[2] Islam, P., Kannappan, A., Kiela, D., Qian, R., Scherrer, N. and Vidgen, B. (2023). FinanceBench: A New Benchmark for Financial Question Answering. arXiv 2311.11944.
> https://arxiv.org/abs/2311.11944

[3] Smock, B., Pesala, R. and Abraham, R. (2021). PubTables-1M: Towards comprehensive table extraction from unstructured documents. Author manuscript, arXiv 2110.00061v3, 18 November.
> https://arxiv.org/abs/2110.00061
> https://arxiv.org/pdf/2110.00061

[4] Pasupat and Liang (2015). Compositional Semantic Parsing on Semi-Structured Tables. ACL-IJCNLP, 1470-1480.
> https://aclanthology.org/P15-1142/

[5] Chen et al. (2021). FinQA: A Dataset of Numerical Reasoning over Financial Data. EMNLP, 3697-3711.
> https://aclanthology.org/2021.emnlp-main.300/

[6] Zhu et al. (2021). TAT-QA: A Question Answering Benchmark on a Hybrid of Tabular and Textual Content in Finance. ACL-IJCNLP, 3277-3287.
> https://aclanthology.org/2021.acl-long.254/

[7] Gao et al. (2023). Enabling Large Language Models to Generate Text with Citations. EMNLP, 6465-6488.
> https://aclanthology.org/2023.emnlp-main.398/

---

# References continued

[8] Chen et al. (2021). WebSRC: A Dataset for Web-Based Structural Reading Comprehension. EMNLP, 4173-4185.
> https://aclanthology.org/2021.emnlp-main.343/

[9] Berkane et al. (2025). LLM-Based Web Data Collection for Research Dataset Creation. Findings of EMNLP, 12610-12622.
> https://aclanthology.org/2025.findings-emnlp.674/

[10] Wang et al. (2025). WildDoc: How Far Are We from Achieving Comprehensive and Robust Document Understanding in the Wild? EMNLP, 22991-23001.
> https://aclanthology.org/2025.emnlp-main.1172/

[11] Hu et al. (2025). mPLUG-DocOwl2: High-resolution Compressing for OCR-free Multi-page Document Understanding. ACL, 5817-5834.
> https://aclanthology.org/2025.acl-long.291.pdf

[12] He et al. (2026). TRACE: Traversal Retrieval-Augmented Chain of Evidence for Document Understanding. ACL, 9806-9825.
> https://aclanthology.org/2026.acl-long.445/

[13] Koh et al. (2024). VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks. ACL, 881-905.
> https://aclanthology.org/2024.acl-long.50/

[14] Takeshita et al. (2026). A11y-Compressor: A Framework for Enhancing the Efficiency of GUI Agent Observations through Visual Context Reconstruction and Redundancy Reduction. ACL Student Research Workshop, 563-580.
> https://aclanthology.org/2026.acl-srw.50/
