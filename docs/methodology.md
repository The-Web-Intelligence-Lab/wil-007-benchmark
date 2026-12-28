# Measurement definitions

## Two fixed lookups

Inputs to both are passive Markdown, a question string and a structured series, column and language. The question string is echoed. The supplied fields drive selection.

    normalize = casefold, replace selected hyphens and minus signs with ASCII minus,
                collapse whitespace
    parse number = strip spaces, for French replace comma by period,
                   otherwise strip commas before three-digit groups,
                   require signed or unsigned decimal digits, parse Decimal
    for each contiguous pipe block:
        use its first line as the header
        skip subsequent dash-rule lines
        retain each data row with its heading and one-based source line
    rank stably by maximum count of distinct shared series words in any cell
    M0 pool = first ranked row
    M4 pool = all ranked rows containing a cell equal to normalized series
    for each cell in pool order:
        skip the series itself and positions beyond header width
        M0 keeps only the first parseable number
        M4 keeps hits at the specified normalized header, even if not numeric
    if qualifier missing: request clarification
    if no hit: insufficient evidence
    if distinct values conflict (including null mixed with a value): conflict
    if null only: insufficient for known missing markers, otherwise abstain
    else: return first value and ordered evidence

For these methods no adaptive check was applied. Joint requires the decimal and first evidence header line, row line and zero-based column. No alternate locator was admitted. First and last eligible positive decimals per row are selected by position, not by distinct value. Five primary questions target the unit field. Selection plus use of the qualifier changes together.

The primary gain is the mean of (wins minus losses) divided by questions within each publisher. The micro contrast divides total net wins by questions. fx.json preserves the original lexicographic group order within grade without publishing names or raw quotes. Python Random(707).choices resamples the ordered list of ratios, with replacement and group count draws per replicate. Replicates number 5,000. Sort means and use indices 124 and 4874. The internal rule also rejected substitution on a joint drop or upper loss bound above two points. No substitution conclusion follows with too few groups.

## Coordinates and evidence

Image joint requires amount, currency, multiplier, date, label, header path, row and column. Equal normalized amounts must both be non-null. Same wrong index means equal answers on amount and column with column unequal to design. A stricter citation also tests the box. The main image table reports joint without that extra condition. Zero human forms were completed.

Version 1 measures the literal at a fixed physical slot. Version 2 checks the printed token, decimal, cell geometry in markup, header and series, context and a bound locator. See v2.py for the exact controlled grammar. Shape is relative to the supplied variant. A consistent locator derived from the key cannot demonstrate independent discovery. The XPath cross-check selects by labels and compares the body, header and metadata to the original input. Neither scorer is a general parser for arbitrary HTML.
