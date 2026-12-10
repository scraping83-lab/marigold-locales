"""Render the language preview from the locale files into the site template."""
import json
from pathlib import Path
from string import Template

SITE = Path("site")
PAGE = Template(Path("templates/preview.html").read_text())
LANGUAGES = (("en", "English"), ("de", "Deutsch"), ("fr", "Français"), ("es", "Español"))


def main():
    source = json.loads(Path("locales/en.json").read_text())
    strings = {"en": source}
    buttons = []
    for code, name in LANGUAGES:
        target = source if code == "en" else json.loads(Path(f"locales/{code}.json").read_text())
        done = [key for key in source if target.get(key)]
        strings[code] = {key: target.get(key) or source[key] for key in source}
        buttons.append(f'<button data-lang="{code}">{name}<small>{len(done)} of {len(source)} translated</small></button>')
        if len(done) < len(source):
            print(f"{name}: {len(done)} of {len(source)} translated, English is shown for the rest")
    nav = "".join(f'<a data-key="{key}">{value}</a>' for key, value in source.items() if key.startswith("nav."))
    page = PAGE.substitute(title="Meadow language preview", buttons="".join(buttons), nav=nav, strings=json.dumps(strings))
    missing = [key for key in source if f'data-key="{key}"' not in page]
    if missing:
        raise SystemExit("The preview has no place for: " + ", ".join(missing))
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(page)
    print(f"Built the preview for {len(LANGUAGES)} languages with {len(source)} strings")


if __name__ == "__main__":
    main()
