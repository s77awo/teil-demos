# Contractor Brand Toolkit builder (saved 16 December 2026)

This is the generator for the contractor Brand Toolkit demos in `demos/`.

- `template-echelon.html`: the master Echelon-style page.
- `build_echelon_style.py cfg.json out.html`: fills the template from a config (name, logo, colours, kickers, figures, advice, drafts). Paths inside it point at the original workspace (`/home/claude/scapes/echelon.html`, `/home/claude/batch1/`), so adjust them if rebuilding elsewhere.
- `patch_advice.py out.html`: run after building.
- `batches/*/content.py` + `mkcfg.py`: the content and colour settings for each batch of prospects. These are worked examples.
- `logos/`: the logos captured for each batch.
- `matte.py`, `keywhite.py`, `whiteonblack.py`, `mlast.sh`: tools for making logos transparent.
- `t3.js`: Playwright check that each built page renders without errors.
