# Where did the fourth column go?

A reviewer asks for Central's closing amount. The automated readers return 507.58 USD. Both put the amount at index 2, counting from zero. The heading is visible. The structure between the two amounts is not.

![Central row reconstruction and annotated source](figures/central.png)

> Reconstruction from the ninth authored fixture. The source contains an empty cell with no dividing line in the supplied image. The lower strip adds a boundary and labels it for explanation. The programs did not see that guide.

## Two useful answers

Index 2 describes the third visible entry. Index 3 describes the fourth source cell. On 42 of 50 synthetic cases with this unmarked separator, both readers found the number and gave index 2. On eight, OCR returned 2 and the local vision model returned 1. Neither reproduced the physical index. That alone tells us nothing about a financial decision.

Store separate fields for the semantic heading, visible position and physical coordinate. If the reviewer has only a crop, allow the physical coordinate to remain unknown. When the source becomes available, compare its version and layout before binding a citation.

> WIL-007   /   Jerry Davis NDJANA MENGUE   /   The Web Intelligence Lab
