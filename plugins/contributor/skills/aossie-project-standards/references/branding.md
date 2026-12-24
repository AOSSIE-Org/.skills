# Branding: BRAND-01 to BRAND-06

Put everything in a `brand/` folder in the project root. If the build needs the files somewhere else
(`public/`, `static/`, app resources), generate or copy them from `brand/`, and say in `Brand.md`
how. Projects that already have `public/brand/` may keep it.

```
brand/
├── Brand.md
├── logo.svg            and dark/light variants, if the logo needs them
├── logomark.svg        the symbol alone, readable at 16 px
└── icons/              favicon.ico, 180 px apple-touch-icon, 192 and 512 px, maskable
```

- **Logo:** a real vector SVG with a `viewBox`, not a PNG embedded in an SVG. You may propose
  drafts; the contributor chooses. Do not imitate AOSSIE's logo or another brand. For a PNG logo, see
  the [conversion guide](https://github.com/AOSSIE-Org/Info/blob/main/Guides/PNG-to-SVG-Conversion-Guide.md).
- **Icons:** derive all sizes from the logomark with one script or command, and record it.
- **Palette:** 4 to 7 colors with names, hex values and roles (primary, accent, background, text,
  error), for light and dark if there are both. Check contrast: 4.5:1 for body text. Use the same
  values as tokens in the code.
- **Typography:** families, weights, sizes and uses. AOSSIE's default is **Inter**; keep it as the
  fallback. Fonts must have an open licence and be bundled, not loaded from a third party.
- **`Brand.md`:** the above, plus how to use the logo (minimum size, clear space, backgrounds).

AOSSIE's own logos, colors and rules are in
[Info/Brand](https://github.com/AOSSIE-Org/Info/blob/main/Brand/Brand.md). Never recolor or redraw AOSSIE's
logo.
