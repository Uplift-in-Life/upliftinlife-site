#!/usr/bin/env python3
"""Static site for upliftinlife.com (company page + one page per app).

Run `python3 build.py`; it writes HTML into docs/ (served by GitHub Pages).
Languages: 14, de is the root. Texts: home page in T below (de, en, bg) and texts_i18n.py; everything about Stiege in
texts_stiege.py; IT services in texts_services.py; Terms and Privacy in legal_texts.py (copied from the app).
"""
import html, json, os
from texts_i18n import T_EXTRA
from texts_stiege import STIEGE
from texts_home import MACROLIA, HINT, VIDEO, STORYBOOK
from texts_get import GET, STIEGE_GET, MACROLIA_GET, MACROLIA_FIRST, STORYBOOK_GET
from legal_texts import LEGAL
from texts_services import SERVICES
import re

DOMAIN = "https://upliftinlife.com"
LANGS = ["de", "en", "bg", "es", "fr", "it", "pl", "nl", "ro", "el", "ru", "uk", "tr", "sr"]
LANG_NAME = {"bg": "Български", "en": "English", "de": "Deutsch", "es": "Español", "fr": "Français", "it": "Italiano", "pl": "Polski", "nl": "Nederlands", "ro": "Română", "el": "Ελληνικά", "ru": "Русский", "uk": "Українська", "tr": "Türkçe", "sr": "Srpski"}
ORDER = list(LANG_NAME)
# How far each app is: "soon", "pre" (pre-registration open) or "live". One word per app changes its label and button
# in all 14 languages. Publish a change only after Google Play really shows the app that way.
STAGE = {"stiege": "soon", "macrolia": "soon", "storybook": "soon"}
# The video brochures, only in a language whose film Dani has approved with its voice: (address, name of the pop-up for
# screen readers, True if the film is wide). {up} = the top folder of the site. A .jpg of the same name beside the film is
# its still picture. No entry: no button in that language. Only films that are true today: while Stiege is not in Google
# Play, neither "now in Google Play" nor "pre-register" may be here (see STAGE).
VIDEOS = {
 "stiege": {
  "bg": ("{up}video/stiege-bg.mp4", "Stiege – видео", True),
  "de": ("{up}video/stiege-de.mp4", "Stiege – Video", True),
  "en": ("{up}video/stiege-en.mp4", "Stiege – video", True),
 },
 "macrolia": {
  "bg": ("https://macrolia.app/video/broshura-bg-0101.mp4", "Macrolia – видео", False),
  "de": ("https://macrolia.app/video/broshura-de-2712.mp4", "Macrolia – Video", False),
  "en": ("https://macrolia.app/video/broshura-en-2712.mp4", "Macrolia – video", False),
 },
}
# The services section on the home page and its link at the bottom of every page. False: neither is shown.
SERVICES_ON = True
# The services "social media", "promotional videos" and "print design" (the last three in texts_services.py) need a second
# trade registration (advertising agency), and offering them already counts. False: the other four are shown.
# Turn on only after that registration and Jordanka's yes.
DESIGN_SERVICES_ON = False
STIEGE_PLAY = "https://play.google.com/store/apps/details?id=app.stiege"
CITY = {"de": "Wien", "en": "Vienna", "bg": "Виена", "es": "Viena", "fr": "Vienne", "it": "Vienna", "pl": "Wiedeń", "nl": "Wenen", "ro": "Viena", "el": "Βιέννη", "ru": "Вена", "uk": "Відень", "tr": "Viyana", "sr": "Beč"}
PREFIX = {l: ("" if l == "de" else l + "/") for l in LANGS}

T = {
 "de": {
  "home_title": "Uplift in Life: Apps aus Wien",
  "home_desc": "Uplift in Life entwickelt ehrliche, durchdachte Apps für den Alltag: Macrolia für Kalorien und Makros, Stiege für die ÖSD-Prüfung.",
  "home_eyebrow": "Apps aus Wien",
  "home_h1": "Apps, die im Alltag helfen.",
  "home_lead": "Uplift in Life ist ein kleines App-Studio in Wien. Jede App macht eine Sache gründlich: einfach zu bedienen und ohne Werbung.",
  "apps_h2": "Unsere Apps",
  "soon": "Bald bei Google Play",
  "more": "Mehr erfahren",
  "values_h2": "Jede unserer Apps ist:",
  "values": [("Einfach zu bedienen", "Vom ersten Tag an verständlich, ohne Anleitung."),
             ("Werbefrei", "Keine Tricks und keine ständigen Kaufaufforderungen.")],
  "imp_title": "Impressum",
  "imp_body": "<p><b>Uplift in Life</b><br>Stolberggasse 31–33/1/14<br>1050 Wien, Österreich<br><a href=\"mailto:support@upliftinlife.com\">support@upliftinlife.com</a></p><p>Die vollständigen Angaben zum Unternehmen (Firmenbuch, UID) werden nach der Gründung im Jänner 2027 ergänzt.</p>",
  "privacy": "Datenschutz",
  "imprint": "Impressum",
  "home": "Startseite",
 },
 "en": {
  "home_title": "Uplift in Life: apps from Vienna",
  "home_desc": "Uplift in Life makes honest, thoughtful apps for everyday life: Macrolia for calories and macros, Stiege for the ÖSD exam.",
  "home_eyebrow": "Apps from Vienna",
  "home_h1": "Apps that help in everyday life.",
  "home_lead": "Uplift in Life is a small app studio in Vienna. Each app does one thing well: easy to use and without ads.",
  "apps_h2": "Our apps",
  "soon": "Coming soon to Google Play",
  "more": "Learn more",
  "values_h2": "Every app we make is:",
  "values": [("Easy to use", "Clear from day one, no manual needed."),
             ("Ad-free", "No tricks and no constant requests to pay.")],
  "imp_title": "Legal notice",
  "imp_body": "<p><b>Uplift in Life</b><br>Stolberggasse 31–33/1/14<br>1050 Vienna, Austria<br><a href=\"mailto:support@upliftinlife.com\">support@upliftinlife.com</a></p><p>Full company details (register number, VAT ID) will be added after the company is founded in January 2027.</p>",
  "privacy": "Privacy",
  "imprint": "Legal notice",
  "home": "Home",
 },
 "bg": {
  "home_title": "Uplift in Life: приложения от Виена",
  "home_desc": "Uplift in Life прави честни и обмислени приложения за всеки ден: Macrolia за калории и макроси, Stiege за изпита ÖSD.",
  "home_eyebrow": "Приложения от Виена",
  "home_h1": "Приложения, които помагат всеки ден.",
  "home_lead": "Uplift in Life е малко студио за приложения във Виена. Всяко приложение прави едно нещо добре: лесно за ползване и без реклами.",
  "apps_h2": "Нашите приложения",
  "soon": "Скоро в Google Play",
  "more": "Научете повече",
  "values_h2": "Всяко наше приложение е:",
  "values": [("Лесно за ползване", "Приложенията са ясни още от първия ден, без нужда от упътване."),
             ("Без реклами", "Без трикове и без постоянни покани за плащане.")],
  "imp_title": "Impressum",
  "imp_body": "<p><b>Uplift in Life</b><br>Stolberggasse 31–33/1/14<br>1050 Виена, Австрия<br><a href=\"mailto:support@upliftinlife.com\">support@upliftinlife.com</a></p><p>Пълните данни на фирмата (фирмен регистър, ДДС номер) ще бъдат добавени след регистрацията ѝ през януари 2027.</p>",
  "privacy": "Поверителност",
  "imprint": "Impressum",
  "home": "Начало",
 },
}

T.update(T_EXTRA)
# Stiege legal pages: in all 14 languages of the app (texts in legal_texts.py, copied from the app)
LEGAL_T = {
 "de": {"terms": "Nutzungsbedingungen", "privacy": "Datenschutzerklärung", "updated": "Zuletzt aktualisiert"},
 "en": {"terms": "Terms of Use", "privacy": "Privacy Policy", "updated": "Last updated"},
 "bg": {"terms": "Условия за ползване", "privacy": "Политика за поверителност", "updated": "Последна актуализация"},
 "es": {"terms": "Condiciones de uso", "privacy": "Política de privacidad", "updated": "Última actualización"},
 "fr": {"terms": "Conditions d’utilisation", "privacy": "Politique de confidentialité", "updated": "Dernière mise à jour"},
 "it": {"terms": "Condizioni d’uso", "privacy": "Informativa sulla privacy", "updated": "Ultimo aggiornamento"},
 "pl": {"terms": "Warunki korzystania", "privacy": "Polityka prywatności", "updated": "Ostatnia aktualizacja"},
 "nl": {"terms": "Gebruiksvoorwaarden", "privacy": "Privacyverklaring", "updated": "Laatst bijgewerkt"},
 "ro": {"terms": "Condiții de utilizare", "privacy": "Politica de confidențialitate", "updated": "Ultima actualizare"},
 "el": {"terms": "Όροι χρήσης", "privacy": "Πολιτική απορρήτου", "updated": "Τελευταία ενημέρωση"},
 "ru": {"terms": "Условия использования", "privacy": "Политика конфиденциальности", "updated": "Последнее обновление"},
 "uk": {"terms": "Умови використання", "privacy": "Політика конфіденційності", "updated": "Останнє оновлення"},
 "tr": {"terms": "Kullanım Koşulları", "privacy": "Gizlilik Politikası", "updated": "Son güncelleme"},
 "sr": {"terms": "Uslovi korišćenja", "privacy": "Politika privatnosti", "updated": "Poslednja izmena"},
}
# label (and button) for the stages "pre" and "live"; "soon" is T[lang]["soon"]
STAGE_T = {
 "de": ("Jetzt bei Google Play vorregistrieren", "Jetzt bei Google Play"),
 "en": ("Pre-register on Google Play", "Get it on Google Play"),
 "bg": ("Регистрирайте се предварително в Google Play", "Изтеглете от Google Play"),
 "es": ("Regístrese previamente en Google Play", "Disponible en Google Play"),
 "fr": ("Préinscrivez-vous sur Google Play", "Disponible sur Google Play"),
 "it": ("Si preregistri su Google Play", "Disponibile su Google Play"),
 "pl": ("Rejestracja wstępna w Google Play", "Pobierz z Google Play"),
 "nl": ("Registreer u vooraf in Google Play", "Ontdek het op Google Play"),
 "ro": ("Preînregistrați-vă pe Google Play", "Disponibil pe Google Play"),
 "el": ("Προεγγραφή στο Google Play", "Διαθέσιμο στο Google Play"),
 "ru": ("Предварительная регистрация в Google Play", "Доступно в Google Play"),
 "uk": ("Попередня реєстрація в Google Play", "Завантажте з Google Play"),
 "tr": ("Google Play’de ön kayıt yaptırın", "Google Play’den indirin"),
 "sr": ("Registrujte se unapred na Google Play", "Preuzmite na Google Play"),
}
# page "not found": title, text, button
NOT_FOUND = {
 "de": ("Diese Seite gibt es nicht", "Vielleicht hat sich die Adresse geändert. Auf der Startseite finden Sie alles Weitere.", "Zur Startseite"),
 "en": ("This page does not exist", "The address may have changed. You will find everything on the home page.", "Go to the home page"),
 "bg": ("Тази страница не съществува", "Възможно е адресът да е променен. Всичко останало ще намерите на началната страница.", "Към началната страница"),
 "es": ("Esta página no existe", "Es posible que la dirección haya cambiado. En la página de inicio encontrará todo lo demás.", "Ir a la página de inicio"),
 "fr": ("Cette page n’existe pas", "L’adresse a peut-être changé. Vous trouverez tout le reste sur la page d’accueil.", "Aller à la page d’accueil"),
 "it": ("Questa pagina non esiste", "Forse l’indirizzo è cambiato. Nella pagina iniziale trova tutto il resto.", "Vai alla pagina iniziale"),
 "pl": ("Ta strona nie istnieje", "Możliwe, że adres się zmienił. Wszystko inne można znaleźć na stronie głównej.", "Do strony głównej"),
 "nl": ("Deze pagina bestaat niet", "Misschien is het adres gewijzigd. Op de startpagina vindt u al het andere.", "Naar de startpagina"),
 "ro": ("Această pagină nu există", "Este posibil ca adresa să se fi schimbat. Pe pagina de start găsiți tot restul.", "La pagina de start"),
 "el": ("Αυτή η σελίδα δεν υπάρχει", "Ίσως η διεύθυνση έχει αλλάξει. Στην αρχική σελίδα θα βρείτε όλα τα υπόλοιπα.", "Στην αρχική σελίδα"),
 "ru": ("Такой страницы нет", "Возможно, адрес изменился. Всё остальное Вы найдёте на главной странице.", "На главную страницу"),
 "uk": ("Такої сторінки немає", "Можливо, адреса змінилася. Усе інше Ви знайдете на головній сторінці.", "На головну сторінку"),
 "tr": ("Bu sayfa bulunamadı", "Adres değişmiş olabilir. Diğer her şeyi ana sayfada bulabilirsiniz.", "Ana sayfaya git"),
 "sr": ("Ova stranica ne postoji", "Možda je adresa promenjena. Sve ostalo ćete naći na početnoj strani.", "Na početnu stranu"),
}
LEGAL_LANGS = [l for l in LANGS if l in LEGAL]
for _l, _a in MACROLIA.items(): T[_l].update(macrolia_tag=_a)
for _l, (_a, _b, _c) in STORYBOOK.items(): T[_l].update(storybook_tag=_a, storybook_txt=_b, home_desc=T[_l]["home_desc"].rstrip(".") + ", " + _c + ".")
for _l, _o in STIEGE.items(): T[_l].update(_o)
for _l, _o in SERVICES.items(): T[_l].update(_o)

CSS = """:root{--bg:#fff;--paper:#f4f7f7;--ink:#1f2a2e;--mut:#55636a;--line:#e1e8e8;--brand:#036462;--ac:#036462;--sun:#ff6b4a;--tint:#e6f1f0;
--body:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Arial,sans-serif}
@media (prefers-color-scheme:dark){:root{--bg:#0f1a1b;--paper:#172526;--ink:#eef3f3;--mut:#a4b3b5;--line:#263739;--brand:#7fd1ca;--ac:#7fd1ca;--tint:#1b3133;color-scheme:dark}}
.stiege{--bg:#fbf7ef;--paper:#fff;--ink:#1d2433;--mut:#5d6575;--line:#e8e1d3;--brand:#24508f;--ac:#2f63b0;--sun:#f2b632;--tint:#eef3fb}
@media (prefers-color-scheme:dark){.stiege{--bg:#121722;--paper:#1a2130;--ink:#eef1f7;--mut:#a3acbd;--line:#2a3344;--brand:#9bbcf0;--ac:#8fb3ef;--tint:#1e2a40}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 var(--body)}
a{color:var(--ac)}img{max-width:100%;display:block}
.w{max-width:1000px;margin:0 auto;padding-inline:max(18px,env(safe-area-inset-left,0px))}
header{display:flex;justify-content:space-between;align-items:center;gap:12px;padding-block:18px}
.brand{display:block;flex:none;line-height:0}
.brand img{height:44px;width:auto}
@media (max-width:480px){.brand img{height:34px}}
@media (max-width:380px){.brand img{height:26px}details.lang summary{padding:6px 10px;font-size:14px}}
.flogo{display:flex;align-items:center;gap:12px}
.flogo img{height:28px;width:auto}
details.lang{position:relative}
details.lang summary{list-style:none;cursor:pointer;white-space:nowrap;font-size:15px;color:var(--ink);border:1px solid var(--line);border-radius:999px;padding:6px 14px;background:var(--paper)}
details.lang summary::-webkit-details-marker{display:none}
details.lang div{position:absolute;right:0;top:calc(100% + 6px);background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:6px;display:grid;grid-template-columns:1fr 1fr;width:max-content;max-width:calc(100vw - 36px);z-index:5;box-shadow:0 10px 30px rgba(0,0,0,.12)}
details.lang a{padding:7px 12px;border-radius:8px;text-decoration:none;color:var(--ink);font-size:15px}
details.lang a[aria-current]{color:var(--brand);font-weight:700}
details.lang a:hover{background:var(--tint)}
.eyebrow{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--ac)}
body:not(.stiege) .eyebrow::before{content:"";display:inline-block;width:22px;height:3px;border-radius:2px;background:var(--sun);vertical-align:middle;margin:-2px 10px 0 0}
h1{font-size:clamp(34px,6vw,58px);line-height:1.05;font-weight:900;letter-spacing:-.02em;margin:10px 0 16px;text-wrap:balance}
h2{font-size:clamp(24px,3.4vw,32px);line-height:1.2;margin:0 0 20px;text-wrap:balance}
h3{margin:0 0 6px;font-size:19px}h1,h2,h3{overflow-wrap:break-word}.shero>div{min-width:0}
.lead{font-size:clamp(18px,2.2vw,21px);color:var(--mut);max-width:40em;margin:0}
section{padding-block:34px}
.hero{padding-top:24px}
.duo{display:grid;grid-template-columns:1.1fr 1fr;gap:36px;align-items:center}
.duo>div{min-width:0}
.duo h1{font-size:clamp(32px,4.6vw,50px)}
.phones{display:flex;justify-content:center;gap:5%;box-sizing:border-box;width:100%;aspect-ratio:1.32;padding:6% 6% 0;overflow:hidden;border-radius:28px}
.phones>*{flex:0 0 42%}
.duo.wide{grid-template-columns:1fr 1.25fr}
.phones.many img{aspect-ratio:520/1106}
.phones.many{--g:14px;gap:var(--g);align-items:flex-start;aspect-ratio:auto;padding:26px 24px}
.phones.many>*{flex:0 1 calc((100% - var(--g)*(var(--n) - 1))/var(--n));max-width:190px}
.phones img{display:block;width:100%;height:auto;filter:drop-shadow(0 10px 18px rgba(30,45,50,.22))}
.apps{align-items:start;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}
.card{background:var(--paper);border:1px solid var(--line);border-radius:20px;padding:22px;display:flex;flex-direction:column;gap:10px}
.card .top{display:flex;gap:14px;align-items:center}
.card img{width:64px;height:64px;border-radius:16px}
.card h3{margin:0 0 4px;font-size:20px;line-height:1.25}
.goal{font-size:20px;line-height:1.35;font-weight:700;color:var(--ink);text-wrap:pretty}
.shero .goal{font-size:clamp(20px,2.6vw,25px);margin:0 0 10px}
.get{border-block:1px solid var(--line)}
.get:last-child{border-bottom:0}
.get summary{display:flex;align-items:center;gap:12px;min-height:52px;cursor:pointer;list-style:none;font-weight:700;color:var(--brand)}
.get summary::-webkit-details-marker{display:none}
.get summary{position:relative}
.get summary::after{content:"";flex:none;margin-left:auto;width:36px;height:36px;border-radius:50%;background:var(--brand)}
.get summary::before{content:"";position:absolute;right:12.5px;top:50%;width:8px;height:8px;margin-top:-7px;border:solid var(--bg);border-width:0 3px 3px 0;transform:rotate(45deg);transition:transform .2s}
.get[open] summary::before{transform:translateY(5px) rotate(225deg)}
.get[open]{padding-bottom:14px}
.get h4{margin:12px 0 4px;font-size:16px}
.ticks{list-style:none;margin:0;padding:0;font-size:16px;line-height:1.45}
.ticks li{position:relative;padding:4px 0 4px 26px}
.ticks li::before{content:"";position:absolute;left:4px;top:9px;width:7px;height:12px;border:solid var(--brand);border-width:0 2.5px 2.5px 0;transform:rotate(42deg)}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px}
.plans>div{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:18px}
.plans>div+div{border:2px solid var(--brand)}
.card p{margin:0}
.pill{display:inline-block;font-size:13px;font-weight:700;color:var(--brand);background:var(--tint);border-radius:999px;padding:3px 10px;align-self:flex-start}
.btn{display:inline-block;margin-top:auto;align-self:flex-start;background:var(--brand);color:#fff;text-decoration:none;font-weight:700;border-radius:12px;padding:10px 16px}
.btn:hover{filter:brightness(1.12)}
@media (prefers-color-scheme:dark){.btn{color:#0f1420}}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.grid3 div{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:18px}
.grid3 p{margin:0;color:var(--mut)}
.shero{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center}
.shero img{width:160px;height:160px;border-radius:36px;box-shadow:0 12px 30px rgba(36,80,143,.18)}
@media (max-width:640px){.shero{grid-template-columns:1fr}.shero img{width:112px;height:112px;border-radius:26px}}
.box{background:var(--tint);border-radius:18px;padding:22px}
.box p{margin:0}
.note{font-size:14px;color:var(--mut);border-top:1px solid var(--line);padding-top:16px}
footer{border-top:1px solid var(--line);padding-block:24px;color:var(--mut);font-size:14px;display:flex;flex-wrap:wrap;gap:8px 18px;justify-content:space-between}
footer a{color:var(--mut)}
.svc{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:10px 16px;margin-top:20px;align-items:start}
.svc details{background:var(--paper);border:1px solid var(--line);border-radius:16px}
.svc summary{display:flex;align-items:center;gap:14px;padding:10px 16px 10px 10px;cursor:pointer;list-style:none}
.svc summary::-webkit-details-marker{display:none}
.svc summary::after{content:"+";margin-left:auto;font-size:24px;line-height:1;color:var(--brand)}
.svc details[open] summary::after{content:"–"}
.svc details:last-child:nth-child(odd){grid-column:1/-1}
.svc summary h3{margin:0;min-width:0}
.svc svg{flex:none;width:44px;height:44px;padding:11px;border-radius:12px;background:var(--tint);color:var(--brand);display:block}
.svc p{margin:0;padding:0 16px 16px 68px;color:var(--mut);font-size:16px}
.cta{margin-top:18px;background:var(--tint);border-radius:18px;padding:20px 22px;display:flex;flex-wrap:wrap;gap:14px 20px;align-items:center;justify-content:space-between}
.cta p{margin:0;font-weight:600}
.cta .btn{margin-top:0;align-self:center}
#services{scroll-margin-top:16px}
.shots{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x proximity;margin:0 calc(-1*max(18px,env(safe-area-inset-left,0px)));padding:4px max(18px,env(safe-area-inset-left,0px)) 14px;list-style:none}
.shots li{flex:none;width:min(66vw,250px);scroll-snap-align:center}
.shots a{display:block;border-radius:18px;overflow:hidden;border:1px solid var(--line)}
.shots img{width:100%;height:auto;display:block}
.shots span:not([style]){display:block;padding:12px 14px 16px;font-weight:700;line-height:1.35;color:var(--brand);text-align:center;text-wrap:balance}
.shots a{background:var(--paper);height:100%;text-decoration:none}

:focus-visible{outline:3px solid var(--ac);outline-offset:3px}
.prices{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0 10px;padding:0;list-style:none;max-width:640px}
.prices li{min-width:0;background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:16px 10px;text-align:center;font-size:15px;color:var(--mut)}
.prices b{display:block;font-size:clamp(20px,5vw,26px);color:var(--ink);white-space:nowrap}
@media (max-width:380px){h1{font-size:30px}.prices{gap:6px}.prices li{padding:12px 4px;font-size:13px}.prices b{font-size:18px}}
.hint{display:flex;gap:6px 14px;flex-wrap:wrap;align-items:center;background:var(--tint);border-radius:14px;padding:10px 8px 10px 16px;font-size:15px}
.hint[hidden]{display:none}
.hint a{font-weight:700}
.hint button{margin-left:auto;width:40px;height:40px;border:0;border-radius:50%;background:none;color:var(--ink);font-size:24px;line-height:1;cursor:pointer}
.card .shot{display:block;border-radius:14px;overflow:hidden;aspect-ratio:9/7}
.card .shot img{width:100%;height:auto;border-radius:0}
.btns{margin-top:4px;display:flex;flex-wrap:wrap;gap:10px}
.btns .btn{margin-top:0}
.btn.sec{background:transparent;color:var(--brand);border:2px solid var(--brand);padding:8px 14px}
.vdlg{padding:0;border:0;border-radius:18px;background:#000;width:min(92vw,calc(86vh*9/16));max-height:94vh;overflow:visible}
.vdlg.wide{width:min(92vw,calc(86vh*16/9),1100px)}.vdlg.wide video{aspect-ratio:16/9}
.vdlg::backdrop{background:rgba(10,20,30,.78)}
.vdlg video{display:block;width:100%;aspect-ratio:9/16;max-height:94vh;border-radius:18px;background:#000}
.vdlg .x{position:absolute;top:-14px;right:-14px;width:40px;height:40px;border-radius:50%;border:0;background:#fff;color:#111;font-size:26px;line-height:40px;cursor:pointer;z-index:1}
@media (max-width:760px){section{padding-block:22px}.hero{padding-top:16px}.duo,.duo.wide{grid-template-columns:1fr;gap:20px}.phones.many{--g:8px;max-width:none;padding:18px 14px}.phones{max-width:460px;border-radius:22px}h2{margin-bottom:14px}.grid3{gap:10px}.grid3 div{padding:14px 16px}}
.adult{margin:14px 0 0;font-weight:700}
.small{font-size:15px;color:var(--mut)}
.shero .btn{margin-top:20px}
.stiege .note+.note{border-top:0;padding-top:0}
"""

# The hint only offers the phone's language, it never switches by itself; × hides it until the next page. Nothing is stored.
PAGE_JS = """<script>
(function(){var y=new Date().getFullYear();if(y>2026)document.getElementById("yr").textContent=y;
var H=%s,h=document.getElementById("hint"),l=(navigator.languages||[navigator.language]).map(function(x){return x.slice(0,2).toLowerCase()}).find(function(x){return H[x]});
var a=l&&l!==document.documentElement.lang&&document.querySelector('details.lang a[lang="'+l+'"]');if(!a)return;
h.lang=l;h.children[0].textContent=H[l][0];h.children[1].textContent=H[l][1];h.children[1].href=a.href;h.children[2].onclick=function(){h.hidden=true};h.hidden=false})();
</script>
""" % json.dumps(HINT, ensure_ascii=False, separators=(",", ":"))

def esc(s): return html.escape(s, quote=True)

def tx(s): return re.sub(r"A1–C1|ÖSD-(?:Prüfung|examen)", r'<span style="white-space:nowrap">\g<0></span>', esc(s))

def page(lang, path, title, desc, body, langs_only=None, extra=""):
    """path: '' for home, 'stiege/', 'impressum/'; langs_only: the languages this page exists in"""
    t = T[lang]
    LANGS_HERE = langs_only or LANGS
    depth = (PREFIX[lang] + path).count("/")
    up = "../" * depth
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{PREFIX[l]}{path}">' for l in LANGS_HERE) + f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/{PREFIX["en"]}{path}">'
    langs = "".join(f'<a href="{up}{PREFIX[l]}{path}" lang="{l}" hreflang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{LANG_NAME[l]}</a>' for l in ORDER if l in LANGS_HERE)
    is_stiege = path.startswith("stiege")
    icons = f'<link rel="icon" href="{up}img/stiege-192.png">' if is_stiege else f'<link rel="icon" href="{up}favicon.svg" type="image/svg+xml"><link rel="icon" href="{up}img/uil-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{up}img/uil-180.png">'
    logo = f'<picture><source srcset="{up}img/uil-logo-dark.svg" media="(prefers-color-scheme:dark)"><img src="{up}img/uil-logo.svg" alt="Uplift in Life" width="213" height="44"></picture>' 
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}/{PREFIX[lang]}{path}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Uplift in Life">
<meta property="og:url" content="{DOMAIN}/{PREFIX[lang]}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{DOMAIN}/img/share-{'stiege' if is_stiege else 'uil'}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{"#24508f" if is_stiege else "#036462"}">
{icons}
<link rel="stylesheet" href="{up}style.css">
</head>
<body{' class="stiege"' if is_stiege else ""}>
<div class="w">
<header><a class="brand" href="{up}{PREFIX[lang]}">{logo}</a><details class="lang"><summary>🌐 {LANG_NAME[lang]} ▾</summary><div>{langs}</div></details></header>
<div class="hint" id="hint" hidden><span></span><a></a><button type="button" aria-label="×">×</button></div>
{body}
<footer><div class="flogo"><picture><source srcset="{up}img/uil-symbol-dark.svg" media="(prefers-color-scheme:dark)"><img src="{up}img/uil-symbol.svg" alt="" width="29" height="28"></picture><span>© <span id="yr">2026</span> Uplift in Life · {CITY[lang]}</span></div><div><a href="{up}{PREFIX[lang]}">{t['home']}</a> · {"".join(f'<a href="{app_url(a, lang, up)}">{esc(a["name"])}</a> · ' for a in apps(lang) if a["url"])}{f'<a href="{up}{PREFIX[lang]}#services">{t["svc_nav"]}</a> · ' if SERVICES_ON else ""}<a href="{up}{PREFIX[lang]}impressum/">{t['imprint']}</a></div></footer>
</div>
{extra}{PAGE_JS}</body>
</html>
"""

def macrolia_url(lang): return f"https://macrolia.app/{'' if lang == 'en' else lang + '/'}"

def stage_label(app, lang): return {"soon": T[lang]["soon"], "pre": STAGE_T[lang][0], "live": STAGE_T[lang][1]}[STAGE[app]]

_SV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ICONS = [  # in the order of the services: mobile app, website, booking, custom software, social media, video, print
 _SV + '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5h3"/></svg>',
 _SV + '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M3 8h18M8 21h8M12 17v4"/></svg>',
 _SV + '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M9 15.5l2 2 4-4"/></svg>',
 _SV + '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/></svg>',
 _SV + '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.8A8 8 0 1 1 21 12z"/><path d="M12 15.5s-3.5-2-3.5-4.2a1.9 1.9 0 0 1 3.5-1 1.9 1.9 0 0 1 3.5 1c0 2.2-3.5 4.2-3.5 4.2z"/></svg>',
 _SV + '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M10 9l5 3-5 3z"/></svg>',
 _SV + '<rect x="4" y="4" width="16" height="17" rx="2"/><path d="M8 2.5v3M12 2.5v3M16 2.5v3M7.5 17.5l3-4 2.5 2.5 1.5-1.5 2 3zM15.5 10.5h.01"/></svg>',
]

def video(app, lang, up):
    """The button and the pop-up player; the file loads only after the tap, without JavaScript the button opens the file."""
    if lang not in VIDEOS.get(app, {}): return "", ""
    src, name, wide = VIDEOS[app][lang]; v = src.replace("{up}", up)
    watch, close = VIDEO[lang]
    btn = f'<a class="btn sec" href="{esc(v)}" data-film="film-{app}">▶ {esc(watch)}</a>'
    return btn, f"""<dialog id="film-{app}" class="vdlg{' wide' if wide else ''}" aria-label="{esc(name)}"><button type="button" class="x" aria-label="{esc(close)}">×</button><video controls playsinline preload="none" data-src="{esc(v)}"></video></dialog>
"""

VIDEO_JS = """<script>
document.querySelectorAll("[data-film]").forEach(function(b){var d=document.getElementById(b.dataset.film),v=d.querySelector("video");
b.addEventListener("click",function(e){e.preventDefault();if(!v.src){v.poster=v.dataset.src.replace(/mp4$/,"jpg");v.src=v.dataset.src}d.showModal();v.play().catch(function(){})});
d.addEventListener("click",function(e){if(e.target===d||e.target.className==="x")d.close()});
d.addEventListener("close",function(){v.pause()})});
</script>
"""

# The apps on the home page, in this order: the phone at the top, the card and the link at the bottom of every page all
# come from here. A new app needs one entry here, its stage in STAGE and its pictures:
# <lang>-phone (520 px wide, frame included, transparent corners), a card picture (shown 9:7 from its top edge), an icon.
#   key: name in STAGE; bg: its colour behind the phones; url: address, {up} = top folder, {p} = language folder, None =
#   no page yet (no button and no link); phone: None = no real screen in this language yet (never show another language's);
#   tag: the goal, one sentence, the leading text of the card;
#   txt: a sentence behind the arrow, or ""; lists: [(heading, lines), …] behind the arrow, always saying what is free and
#   what needs a subscription
# Languages in which we have the real start screen of Enchanted Storybook; a new language without one shows its icon in the card.
STORYBOOK_SCREENS = set(LANGS)

def apps(lang):
    t = T[lang]
    return [
        {"key": "stiege", "name": "Stiege", "bg": "#f8e7c8", "url": "{up}{p}stiege/", "icon": "stiege-256.webp",
         "phone": (f"stiege/{lang}/phone.webp", 520, 1100), "shot": (f"stiege/{lang}/card.webp", 900, 700),
         "tag": t["stiege_tag"], "txt": "", "lists": stiege_lists(lang)},
        {"key": "macrolia", "name": "Macrolia", "bg": "#bfe0cb", "url": macrolia_url(lang), "icon": "macrolia-192.png",
         "phone": (f"macrolia/{lang}-phone.webp", 520, 1106), "shot": (f"macrolia/{lang}.webp", 540, 760),
         "tag": t["macrolia_tag"], "txt": MACROLIA_FIRST[lang], "lists": MACROLIA_GET[lang]},
        {"key": "storybook", "name": "Enchanted Storybook", "bg": "#b9d3e4", "url": None, "icon": "storybook-256.webp",
         "phone": (f"storybook/{lang}-phone.webp", 520, 1106) if lang in STORYBOOK_SCREENS else None,
         "shot": (f"storybook/{lang if lang in STORYBOOK_SCREENS else 'card'}.webp", 900, 700),
         "tag": t["storybook_tag"], "txt": t["storybook_txt"], "lists": [("", STORYBOOK_GET[lang])]},
    ]

def stiege_lists(lang):
    free_h, free, sub = STIEGE_GET[lang]
    return [(free_h, free), (GET[lang][1], sub)]

def ticks(lines): return '<ul class="ticks">' + "".join(f"<li>{tx(x)}</li>" for x in lines) + "</ul>"

def app_url(a, lang, up): return a["url"] and a["url"].replace("{up}", up).replace("{p}", PREFIX[lang])

def phones(lang, up):
    """Two phones run out of the picture at the bottom; from three on they are smaller and shown whole. Always one height."""
    A = [a for a in apps(lang) if a["phone"]]; n = len(A)
    def one(a):
        src, w, h = a["phone"]; url = app_url(a, lang, up); img = f'<img src="{up}img/{src}" alt="{esc(a["name"])}" width="{w}" height="{h}">'
        return f'<a href="{url}">{img}</a>' if url else f"<span>{img}</span>"
    items = "".join(map(one, A))
    stops = ",".join(a["bg"] for a in A)
    return f'<div class="phones{" many" if n > 2 else ""}" style="--n:{n};background-image:linear-gradient(115deg,{stops})">{items}</div>'

def card(lang, a, up, more=""):
    url = app_url(a, lang, up); src, w, h = a["shot"]
    img = f'<img src="{up}img/{src}" alt="" width="{w}" height="{h}">'
    pic = f'<a class="shot" href="{url}" tabindex="-1" aria-hidden="true">{img}</a>' if url else f'<span class="shot">{img}</span>'
    btns = (f'<a class="btn" href="{url}">{esc(T[lang]["more"])}</a>' if url else "") + more
    inner = (f"<p>{esc(a['txt'])}</p>" if a["txt"] else "") + "".join((f"<h4>{esc(h)}</h4>" if h else "") + ticks(x) for h, x in a["lists"])
    get = f'<details class="get"><summary>{esc(GET[lang][0])}</summary>{inner}</details>'
    return f"""<div class="card">{pic}<div class="top"><img src="{up}img/{a['icon']}" alt="" width="64" height="64"><div><h3>{esc(a['name'])}</h3><span class="pill">{esc(stage_label(a['key'], lang))}</span></div></div><p class="goal">{tx(a['tag'])}</p>{get}{f'<div class="btns">{btns}</div>' if btns else ""}</div>"""

def home(lang):
    t = T[lang]; up = "../" * PREFIX[lang].count("/")
    vals = "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in t["values"])
    svcs = "".join(f"<details><summary>{ICONS[i]}<h3>{esc(a)}</h3></summary><p>{esc(b)}</p></details>" for i, (a, b) in enumerate(t["svc"][:None if DESIGN_SERVICES_ON else -3]))
    services = "" if not SERVICES_ON else f"""
<section id="services"><div class="eyebrow">{esc(t['svc_eyebrow'])}</div><h2 style="margin-top:8px">{esc(t['svc_h2'])}</h2><p class="lead">{esc(t['svc_lead'])}</p>
<div class="svc">{svcs}</div>
<div class="cta"><p>{esc(t['svc_cta'])}</p><a class="btn" href="mailto:support@upliftinlife.com">{esc(t['svc_btn'])}</a></div></section>"""
    films = {a["key"]: video(a["key"], lang, up) for a in apps(lang)}
    cards = "\n".join(card(lang, a, up, films[a["key"]][0]) for a in apps(lang))
    players = "".join(d for _, d in films.values())
    body = f"""<section class="hero duo{' wide' if sum(bool(a['phone']) for a in apps(lang)) > 2 else ''}"><div><div class="eyebrow">{esc(t['home_eyebrow'])}</div><h1>{esc(t['home_h1'])}</h1><p class="lead">{esc(t['home_lead'])}</p></div>
{phones(lang, up)}</section>
<section><h2>{esc(t['apps_h2'])}</h2><div class="apps">
{cards}
</div></section>
<section><h2>{esc(t['values_h2'])}</h2><div class="grid3">{vals}</div></section>{services}"""
    return page(lang, "", t["home_title"], t["home_desc"], body, extra=players + VIDEO_JS if players else "")

# A partner's QR code or the flyer may open this page with ?code=IVAN24 and/or ?utm_source=flyer. Both go on to the Google
# Play link and to the other languages of the page. The app reads only "code" (InstallReferral.kt); it is the partner's
# code, so nothing else may ever be sent under that name. Nothing is stored: no cookies.
PASS_ON = """<script>
(function(){var q=new URLSearchParams(location.search),r=[],p=[],s=(q.get("utm_source")||"").replace(/[^\\w-]/g,"").slice(0,40),c=(q.get("code")||"").toUpperCase().replace(/[^A-Z0-9]/g,"").slice(0,16);
if(s){r.push("utm_source="+s);p.push("utm_source="+s)}
if(c.length>2){r.push("code="+c);p.push("code="+c)}
if(!p.length)return;
document.querySelectorAll("a.play").forEach(function(a){a.href+="&referrer="+encodeURIComponent(r.join("&"))});
document.querySelectorAll("details.lang a").forEach(function(a){a.href+="?"+p.join("&")});})();
</script>
"""

def play_button(lang):
    if STAGE["stiege"] == "soon": return ""
    return f'<a class="btn play" href="{esc(STIEGE_PLAY)}">{esc(stage_label("stiege", lang))}</a>'

def stiege(lang):
    t = T[lang]; up = "../" * (PREFIX[lang] + "stiege/").count("/")
    feats = "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in t["s_feat"])
    shots = "".join(f'<li><a href="{up}img/stiege/{lang}/{i}.webp"><img src="{up}img/stiege/{lang}/{i}.webp" alt="" width="720" height="1105" loading="lazy"><span>{tx(c)}</span></a></li>' for i, c in enumerate(t["s_shots"], 1))
    plans = "".join(f"<div><h3>{esc(h)}</h3>{ticks(x)}</div>" for h, x in stiege_lists(lang))
    prices = "".join(f"<li><b>{esc(a)}</b>{esc(b)}</li>" for a, b in t["s_prices"])
    eyebrow = f"""<div class="eyebrow">{esc(t['soon'])}</div>""" if STAGE["stiege"] == "soon" else ""
    btn = play_button(lang); vbtn, vdlg = video("stiege", lang, up)
    body = f"""<section class="hero shero"><img src="{up}img/stiege-256.webp" alt="Stiege" width="160" height="160"><div>{eyebrow}<h1>{tx(t['s_h1'])}</h1><p class="goal">{tx(t['stiege_tag'])}</p><p class="lead">{tx(t['s_lead'])}</p><p class="adult">{esc(t['s_adult'])}</p>{btn}{vbtn}</div></section>
<section><h2>{esc(t['s_shots_h2'])}</h2><ul class="shots">{shots}</ul></section>
<section><h2>{esc(t['s_feat_h2'])}</h2><div class="grid3">{feats}</div></section>
<section><h2>{esc(GET[lang][0])}</h2><div class="plans">{plans}</div><ul class="prices">{prices}</ul><p class="small">{esc(GET[lang][2])} {esc(t['s_price_note'])}</p>{btn}</section>
<section><div class="box"><h2>{esc(t['s_name'])}</h2><p>{esc(t['s_name_txt'])}</p></div></section>
<section><p class="note">{esc(t['s_note'])}</p><p class="note">{esc(t['s_contact'])} <a href="mailto:support@upliftinlife.com">support@upliftinlife.com</a><br>{legal_links(lang, up)}</p></section>"""
    return page(lang, "stiege/", t["s_title"], t["s_desc"], body, extra=PASS_ON + (vdlg + VIDEO_JS if vdlg else ""))

def flyer():
    """/stiege/flyer/ is printed as a QR code on the German flyer, so this address must work forever."""
    to = "../?utm_source=flyer"
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Stiege</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{DOMAIN}/stiege/"><meta http-equiv="refresh" content="0;url={to}"></head>
<body><p><a href="{to}">Stiege</a></p></body></html>
"""

def not_found():
    """GitHub Pages shows 404.html for every wrong address; the language is the first part of that address, else German."""
    a, b, c = NOT_FOUND["de"]
    body = f"""<section class="hero"><h1 id="nf1">{esc(a)}</h1><p class="lead" id="nf2">{esc(b)}</p><p><a class="btn" id="nf3" href="/">{esc(c)}</a></p></section>"""
    data = json.dumps({l: v for l, v in NOT_FOUND.items() if l != "de"}, ensure_ascii=False)
    script = f"""<script>
(function(){{var l=location.pathname.split("/")[1],t={data}[l];if(!t)return;document.documentElement.lang=l;document.title=t[0];
["nf1","nf2","nf3"].forEach(function(id,i){{document.getElementById(id).textContent=t[i]}});document.getElementById("nf3").href="/"+l+"/"}})();
</script>
"""
    s = page("de", "", a, a, body, extra=script)
    s = re.sub(r'<details class="lang">.*?</details>|<div><a href="[^"]*">Startseite.*?</div>', "", s, flags=re.S).replace(PAGE_JS, "")  # these are only in German
    s = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\n?', "", s).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    return re.sub(r'(href|src|srcset)="(?![/#]|https?:|mailto:)', r'\1="/', s)  # shown at any depth, so from the root

def legal_links(lang, up):
    ll = lang if lang in LEGAL_LANGS else "en"
    return " · ".join(f'<a href="{up}{PREFIX[ll]}stiege/{k}/">{esc(LEGAL_T[ll][k])}</a>' for k in ("terms", "privacy"))

def legal_inline(line):
    s = esc(line)
    s = re.sub(r"^\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = s.replace("support@upliftinlife.com", '<a href="mailto:support@upliftinlife.com">support@upliftinlife.com</a>')
    for host in ("www.ombudsstelle.at", "dsb.gv.at"):
        s = s.replace(host, f'<a href="https://{host}/">{host}</a>')
    return s

def legal(lang, key):
    lt = LEGAL_T[lang]; up = "../" * (PREFIX[lang] + f"stiege/{key}/").count("/")
    out, in_list = [], False
    for line in [x.strip() for x in LEGAL[lang][key].split("\n") if x.strip()]:
        if line.startswith("- "):
            if not in_list: out.append("<ul>"); in_list = True
            out.append(f"<li>{legal_inline(line[2:])}</li>"); continue
        if in_list: out.append("</ul>"); in_list = False
        out.append(f"<h3>{legal_inline(line[3:])}</h3>" if line.startswith("## ") else f"<p>{legal_inline(line)}</p>")
    if in_list: out.append("</ul>")
    other = "privacy" if key == "terms" else "terms"
    body = f"""<section class="hero legal"><div class="eyebrow" lang="de">Stiege</div><h1>{esc(lt[key])}</h1><p class="note">{esc(lt['updated'])}: {LEGAL[lang][key + '_date']} · <a href="{up}{PREFIX[lang]}stiege/{other}/">{esc(lt[other])}</a></p>
{"".join(out)}</section>"""
    return page(lang, f"stiege/{key}/", f"Stiege · {lt[key]}", f"Stiege: {lt[key]}", body, langs_only=LEGAL_LANGS)

def impressum(lang):
    t = T[lang]
    body = f"""<section class="hero"><h1>{esc(t['imp_title'])}</h1>{t['imp_body']}</section>"""
    return page(lang, "impressum/", t["imp_title"] + " · Uplift in Life", t["imp_title"], body)

def write(p, s):
    p = os.path.join("docs", p); os.makedirs(os.path.dirname(p) or "docs", exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    for l in LANGS:
        write(PREFIX[l] + "index.html", home(l))
        write(PREFIX[l] + "stiege/index.html", stiege(l))
        write(PREFIX[l] + "impressum/index.html", impressum(l))
    for l in LEGAL_LANGS:
        for k in ("terms", "privacy"):
            write(PREFIX[l] + f"stiege/{k}/index.html", legal(l, k))
    write("stiege/flyer/index.html", flyer())
    write("404.html", not_found())
    write("style.css", CSS)
    write("CNAME", "upliftinlife.com\n")  # img/uil-*.svg|png and favicon.svg are brand files, not generated here
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    urls = [f"{DOMAIN}/{PREFIX[l]}{p}" for l in LANGS for p in ("", "stiege/", "impressum/")] + [f"{DOMAIN}/{PREFIX[l]}stiege/{k}/" for l in LEGAL_LANGS for k in ("terms", "privacy")]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("built", len(urls), "pages")
