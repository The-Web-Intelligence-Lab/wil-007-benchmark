# Offline replay

From the source root, first verify the release archive against its external digest. CHECKSUMS binds the distributed files except itself. Run without optimization.

    python3 -B replay.py

The standard library path regenerates 500 documents and keys, checks per-document flags against all ten summaries and tests both historical scorers, the external exercise, frozen matrices, summaries, bootstrap and mutations. It creates temporary files only. To rebuild PDFs, figures and run XPath checks, provision the environment first. With a compatible wheelhouse this can be done without a package index.

    python3 -m venv .venv
    .venv/bin/python -m pip install --no-index --find-links /path/to/wheels -r requirements.txt
    .venv/bin/python -B test_png.py
    .venv/bin/python -B replay.py --full build
    .venv/bin/python -B test_artifacts.py build

Use a fresh output name. The optional packages are Pillow and ReportLab for figures and PDFs, charset-normalizer for ReportLab, and lxml for XPath. Versions match the tested CPython 3.12.16 environment on macOS 27.2.1 arm64. The installation example is illustrative. Tests used an isolated environment populated from existing installed distributions. Runtime fingerprints describe local installed files, not hashes of portable installable wheels.

The full path regenerates the expected score files in temporary storage and checks their bytes. The PDF builds use fixed metadata, standard viewer fonts and image content identifiers. PNG output can vary with platform or compression libraries. SVG and PNG express the same diagram, with different font rendering. The full replay requires exact SVG bytes and compares the rebuilt single-frame RGB PNG by dimensions and decoded samples. A compression difference is reported. The artifact test checks the three rebuilt PDFs by SHA-256. GitHub Actions specifies both Ubuntu and macOS full builds. A local run cannot attest to hosted CI.

For distributed files, obtain the SHA-256 of SHA256SUMS through a trusted channel. Verify it first, then run shasum -a 256 -c SHA256SUMS in the release directory. The pixel rule never applies to that check or to source CHECKSUMS. A locally replaced manifest is insufficient proof of authenticity.

    python3 -B dataset/generate.py regenerated
    python3 -B benchmark/score_response.py --all benchmark/example.jsonl

Optional image drawing requires Pillow and --fonts REGULAR BOLD after the output directory. Supply two licensed font paths. No font is required for JSONL regeneration. Flags are derived from historical readings, so generation cannot produce them. See the [data dictionary](../dataset/README.md). Only the 30 stored v2 designs support trace checks. An independent four-field answer is scored against a key, without recovering a past reader response. FX remains grouped.

The paper sources, figure code and bibliography are included in the main source archive. The three standalone PDFs are release attachments. For offline reproduction no acquisition, reader, guest or provider tool is required.

For each entry in runtime.json the fingerprint hashes UTF-8 lines sorted by distribution-relative filename and joined by LF without a final newline. Each line contains the filename, a space and the lowercase SHA-256 of its installed bytes. Exclude metadata, paths outside the package, bytecode and files without RECORD digests. Some native libraries in the signed macOS runtime differ from their wheel RECORD checksums. These fingerprints describe the installation used and cannot substitute for checking wheel provenance.
