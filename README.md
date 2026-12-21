# We Choose Each Other

[A manifesto for conviviality in the age of artificial intelligence](https://burningtree.github.io/we-choose-each-other/), available in English, Czech, German, Spanish and French.

## Local preview

Run these commands from the repository root with Python 3.8 or newer.

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local preview](http://127.0.0.1:8000/). Rebuild after editing the source files.

## Editing

- The files in `content/` hold the translations. Keep one paragraph per line and preserve the vertical bars separating the cover lines, interface labels and closing quotation.
- `build.py` generates one HTML page for each language.
- `static/` contains the scripts, stylesheets, artwork, fonts and font licenses.

## Deployment

Every push to `main` runs the [Pages workflow](https://github.com/burningtree/we-choose-each-other/actions/workflows/pages.yml). It builds and publishes only `dist/`. You can also run it manually from GitHub Actions.
