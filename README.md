# upliftinlife.com

Company website for Uplift in Life (Macrolia, Stiege), served by GitHub Pages from `docs/` on `main`.

- Never edit the HTML in `docs/`: change the texts or `build.py`, then run `python3 build.py`.
- Texts: home page in `build.py` (de, en, bg) and `texts_i18n.py`, Stiege in `texts_stiege.py`, IT services in `texts_services.py`, Terms and Privacy in `legal_texts.py` (1:1 from the app).
- `STAGE` in `build.py` says how far each app is (soon, pre, live) and changes labels and buttons in all languages.
- These addresses must never change: `/stiege/terms/`, `/stiege/privacy/`, `/stiege/config.json` (the app uses them) and `/stiege/flyer/` (printed QR code).
