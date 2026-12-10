# marigold-locales

Meadow is a houseplant-care app launching in Germany, France and Spain next month. Every label its users see lives in `locales/`: `en.json` is the source and `de.json`, `fr.json` and `es.json` are the translations. The language preview is rendered from those files by `scripts/build_preview.py` into `templates/preview.html`. The workflow then pushes the built page to the `gh-pages` branch, which GitHub Pages serves as the live preview site.

Last week's beta shipped a German checkout whose button still read "Place order", and the Spanish navigation was missing a link: a developer added the new string to `en.json`, pasted the English line into `de.json` and never opened `es.json`. From now on no change merges unless every translation carries every source string, translated. The preview is rebuilt from the files on every change.
