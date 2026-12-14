# Bundled fonts

24 weights of 14 families, all under the SIL Open Font License 1.1 (licences in `licenses/`). Use them through `scripts/fonts.py`; run `python scripts/fonts.py list` to see each one's voice and coverage.

Each font is two files:

- `<id>.woff`: the font, cut to Latin (Latin-1, Latin Extended-A, common punctuation, ₦, Yoruba letters where the family has them), with hinting removed. Embed it in an SVG for `<text>`.
- `<id>.json`: character widths for measuring, and glyph outlines for drawing names and headings as paths, with no font embedded.

These are modified (subset) versions of the original fonts, redistributed under the OFL. The families are Anybody, Archivo, Bagel Fat One, Big Shoulders, Caveat, Dela Gothic One, Familjen Grotesk, Gabarito, Jersey 10, Martian Mono, Nunito, Red Hat Display, Shrikhand and Signika.

If a direction needs a voice none of these has, download an OFL font from Google Fonts and embed it whole as base64 `@font-face`. Without a subsetting tool the file is larger, so use it for few lines, or draw those lines as outlines in another font. Credit any font you add in the SVG's comment.

The maintainer rebuilds this folder with a local script that isn't part of the published repo; the skill never needs it. To suggest a font, open an issue with its name and licence.
