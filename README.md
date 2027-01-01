# upliftinlife.com

Company website for Uplift in Life (Macrolia, Stiege), served by GitHub Pages from `docs/` on `main`.

- Never edit the HTML in `docs/`: change the texts or `build.py`, then run `python3 build.py`.
- Texts: home page in `build.py` (de, en, bg) and `texts_i18n.py`, Stiege in `texts_stiege.py`, services in `texts_services.py` (`SERVICES_ON` in `build.py` shows the section, `DESIGN_SERVICES_ON` adds social media, videos and print design), Terms and Privacy in `legal_texts.py` (1:1 from the app).
- `STAGE` in `build.py` says how far each app is (soon, pre, live) and changes labels and buttons in all languages.
- These addresses must never change: `/stiege/terms/`, `/stiege/privacy/`, `/stiege/config.json` (the app uses them) and `/stiege/flyer/` (printed QR code).

## Pictures of the apps

- `docs/img/stiege/<lang>/1..7.webp`: Google Play screenshots without their printed caption; the caption is text (`s_shots` in `texts_stiege.py`). `card.webp` is for the card, `phone.webp` for the top of the home page.
- `docs/img/macrolia/<lang>.webp` (card) and `<lang>-phone.webp` (top of the home page): from the Macrolia project.
- No counts that can change with the content (tasks, topics, words, mock exams) in the texts. The limit of 30 AI evaluations a month and the prices must be stated and must match the app.
- `docs/img/storybook/`: Enchanted Storybook. `<lang>-phone.webp` (top of the home page) and `<lang>.webp` (card) show its real start screen in all 14 languages, from the Enchanted Storybook project. A language that is not in `STORYBOOK_SCREENS` shows the icon (`card.webp`) and two phones at the top.

## Videos

`VIDEOS` in `build.py`: one line per app and language, only for a film that is approved with its voice and true today. Stiege's films are in `docs/video/` (`stiege-<lang>.mp4`, its still picture `stiege-<lang>.jpg`); Macrolia's stay on macrolia.app. Keep an address that was published: people share it.

## A new app on the home page

One entry in `apps()` in `build.py` (the comment above it explains the fields), its stage in `STAGE`, its texts in `texts_home.py`, what the user gets (behind the arrow) in `texts_get.py`, its pictures in `docs/img/`. The phones at the top, the cards and the footer links follow by themselves.
