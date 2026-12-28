# WIL-007 v1.0.0-rc.2

This methods preprint asks whether an image can identify the physical index of a cell. On 42 of 50 synthetic cases with unmarked separators, two programs returned the correct amount and the same index inconsistent with the original grid. Visible position and structural position can differ. The prospective FX comparison remains INCONCLUSIVE.

The source archive includes the full paper sources and figures, public response exercise, historical trace replay, tests and rights map. Check SHA256SUMS first. Run python3 -B replay.py after extraction. See docs/reproducibility.md for the optional PDF build. Original software is covered by Apache-2.0, original content by CC-BY-4.0 within the applicable rights. Raw institutional pages, human forms and private images are excluded. No human annotation or external peer review is claimed.

## Changes since rc.1

An independent Linux technical replay found that PNG compression could change file bytes while preserving every RGB sample. The rebuilt single-frame RGB PNG now requires identical dimensions and pixel bytes. Released files retain strict SHA-256 checks. Tests cover re-encoding, a one-bit change in one pixel, size, mode, format and animation. CI specifies complete Linux and macOS builds.

The paper now compares blank-cell annotation and header canonicalization with the observability of source positions. The separate data archive adds 500 synthetic designs, keys and paired reader flags. The source package adds regeneration, a recount and an optional 500-case response scorer. A recount cannot recover raw judgments. The 30 browser designs, historical traces, outputs, registration decisions and FX estimates are unchanged. No new observations were collected.
