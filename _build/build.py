"""Generates the static Kwispelboek site (NL, kwispelboek.app) and the Wagbook site (EN, wagbook.app).

English pages are written to ../wagbook-site (its own repo); kwispelboek.app/en/... only redirects there.

Run:  python -I _build/build.py
Jekyll (GitHub Pages) skips folders starting with "_", so this script is not published.
"""
from html import escape
from pathlib import Path
import json
import re
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blog_content import ARTICLES, BLOG_T, DATE as BLOG_DATE  # noqa: E402
import extra  # noqa: E402
import guides  # noqa: E402
import tag_page  # noqa: E402
ARTICLES = [a for a in ARTICLES if a["key"] not in guides.MOVED]  # these topics live on as guides

CSS_V = "8"

MONTHS = {"nl": ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"],
          "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}


def art_date(a):
    return a.get("date", BLOG_DATE)


def nice_date(iso, lang):
    y, m, d = map(int, iso.split("-"))
    return f"{d} {MONTHS[lang][m - 1]} {y}"


def site_lastmod():
    return max([BLOG_DATE] + [art_date(a) for a in ARTICLES])

SITE = Path(__file__).resolve().parent.parent
DOMAIN = "https://kwispelboek.app"
EN_DOMAIN = "https://wagbook.app"
EN_SITE = SITE.parent / "wagbook-site"
# Real reviews only, supplied by the owner: [("quote", "name, place"), ...]. Empty list = no section.
REVIEWS = {"nl": [], "en": []}

UPDATED = {"nl": "20 december 2026", "en": "20 December 2026"}
MAIL = "contact@grounded-studio.app"

PLAY_URL = "https://play.google.com/store/apps/details?id=groundedstudio.kwispelboek.app"
PLAY_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.18 23.75c.36.2.78.22 1.15.07l12.5-11.5L13.67 9 3.18 23.75Z" fill="#EA4335"/>'
            '<path d="M20.82 10.26a1.5 1.5 0 0 0 0-2.52l-3.17-1.84-3.64 3.35 3.64 3.35 3.17-1.34Z" fill="#FBBC04"/>'
            '<path d="M3.18.25 13.67 9l3.16-2.9L4.33.18C3.96.03 3.54.05 3.18.25Z" fill="#4285F4"/>'
            '<path d="M3.18.25C2.49.64 2 1.38 2 2.25v19.5c0 .87.49 1.61 1.18 2l10.49-12L3.18.25Z" fill="#34A853"/></svg>')
MAIL_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>')

T = {
 "nl": {
  "name": "Kwispelboek", "other": "en", "path": "/", "privacy": "/privacy/",
  "title": "Kwispelboek – Huisdier logboek voor hond, kat & meer",
  "desc": "Vaccinaties, ontworming, medicijnen en dierenartsbezoeken van al je huisdieren op één plek, met herinneringen op tijd. Zonder account, gratis voor Android.",
  "menu_open": "Menu openen", "menu_close": "Menu sluiten", "menu_play": "Gratis in Google Play",
  "nav": [("#functies", "Functies"), ("#schermen", "Screenshots"), ("#pro", "Prijzen"), ("#faq", "Vragen"), ("/hulpmiddelen/", "Hulpmiddelen"), ("/blog/", "Blog")],
  "h1": 'Kwispelboek – huisdier logboek &amp; vaccinatieherinnering',
  "slogan": 'Zorg voor je maatje,<br><span class="accent">zonder iets te vergeten</span>',
  "kw_alt": "Kwispel, de mascotte van Kwispelboek",
  "pro_month": "Kwispelboek PRO per maand", "pro_year": "Kwispelboek PRO per jaar",
  "lead": "Kwispelboek houdt vaccinaties, ontworming, medicijnen, dierenartsbezoeken en gewicht van al je dieren bij en herinnert je op het juiste moment. Afvinken met een pootstempel, een agenda met een kleur per dier en confetti als alles gedaan is. Geen account nodig. Je gegevens staan op je telefoon; alleen als je samen bijhoudt of met AI scant, gaat er iets versleuteld via onze server.",
  "soon_small": "ONTDEK HET OP", "soon": "Google Play", "hl": "nl", "see_features": "Bekijk de functies",
  "notify": "Vraag of idee? Mail ons", "notify_subject": "Vraag over Kwispelboek",
  "badges": ["Gratis te gebruiken", "Geen account", "Geen advertenties"],
  "alt_today": "Kwispelboek: het Vandaag-scherm met wat er nog te doen is, je dieren en de dagelijkse routine",
  "alt_profile": "Kwispelboek: profiel van een hond met de tabbladen Zorg, Gezondheid en Paspoort",
  "trust": [("🔒", "Geen account nodig"), ("🚫", "Geen advertenties of tracking"), ("🐾", "Hond, kat, konijn, vogel & meer"), ("💬", "Nederlands & Engels")],
  "feat_eyebrow": "Functies", "feat_title": "Alles voor de gezondheid van je dier, op één plek",
  "feat_lead": "Voor baasjes die rust willen: niets vergeten, alles bij de hand, en het mag best een beetje leuk zijn.",
  "reasons": [
   ("🔔", "", "Nooit meer een vaccinatie of ontworming vergeten", "Herinneringen voor vaccinaties, ontworming, vlooien- en tekenmiddel en medicijnen, zo ver vooraf als jij wilt."),
   ("☀️", "amber", "Elke dag in één oogopslag", "Bovenaan zie je meteen wat er nog te doen is, voor al je dieren samen. Tik erop voor de hele lijst en vink af met één tik."),
   ("💊", "sage", "Medicijnen en kuren onder controle", "Per dag, doorlopend of als kuur, met een melding op het juiste tijdstip en een teller voor de dosis."),
   ("🩺", "", "Alles bij de hand bij de dierenarts", "Bezoeken, kosten, gewichtsgrafiek en paspoortgegevens op één plek. Met PRO ook als PDF."),
   ("👨‍👩‍👧", "amber", "Samen met je huisgenoten", "Koppel telefoons met een code. Wat de één afvinkt, ziet de ander ook, versleuteld en zonder account."),
   ("🎁", "sage", "Gratis en zonder advertenties", "Tot 2 dieren gratis, zonder account. PRO voor meer dieren, PDF’s en scannen met AI."),
  ],
  "all_feats": "Alle {n} functies bekijken",
  "video_eyebrow": "Video", "video_title": "Je huisdier leeft op je scherm", "video_more": "Meer over de video",
  "reviews_eyebrow": "Reviews", "reviews_title": "Wat baasjes zeggen",
  "features": [
   ("☀️", "", "Vandaag in één oogopslag", "Bovenaan staat wat er nog te doen is, zoals ‘Nog te doen: 2× eten · 3× uitlaten’. Tik erop voor de lijst van vandaag. Daaronder ‘Nu doen’ op volgorde van belang en een balk met de hele week. Voor al je dieren samen.", False),
   ("🐾", "amber", "Afvinken is een feestje", "Tik op ✓ en er verschijnt een pootstempel. Alles gedaan? Dan komen er confetti en een blije Kwispel, en houd je je reeks bij.", False),
   ("➕", "", "Alles noteren met één knop", "De grote gele + in het midden: vaccinatie, medicijn, gewicht, dierenartsbezoek, dagboek, maandfoto of paspoort scannen. Kies wat, kies voor wie, klaar.", False),
   ("🔔", "", "Herinneringen op tijd", "Vaccinaties, ontworming en vlooien- en tekenmiddel met herhaalschema. Een melding vooraf én op de dag zelf.", False),
   ("📅", "sage", "Agenda per maand", "Gekleurde stipjes per dier laten zien wat er wanneer komt, met verjaardagen en adoptiedagen erbij.", False),
   ("🎨", "amber", "Elk dier een eigen kleur", "Kies uit acht kleuren. Die kleur komt overal terug: op de kaart, in de agenda en bij de taken.", False),
   ("🖍️", "sage", "Jouw kleuren", "Kies uit vijf kleurthema’s voor de hele app, van oceaanblauw tot koraal.", False),
   ("💊", "sage", "Medicijnen & kuren", "Dosis met − en +, tijden per dag, doorlopend of als kuur. Je ziet in blokjes hoe ver de kuur is.", False),
   ("👨‍👩‍👧", "", "Samen bijhouden", "Koppel de telefoon van je partner, huisgenoot of oppas met een code. Wat de één afvinkt, ziet de ander ook. Versleuteld, zonder account; foto’s blijven op je eigen telefoon.", False),
   ("🍽️", "amber", "Dagelijkse routine in bubbels", "Eten, uitlaten en de kattenbak staan als een rij ronde bubbels op Vandaag. Tik op een rondje als het gedaan is; de hele dag staat op een eigen pagina. Je krijgt een seintje op tijd, en met Gedaan in de melding vink je het af zonder de app te openen. Met Samen bijhouden ziet je huisgenoot meteen wie er al gevoerd heeft.", False),
   ("🐾", "sage", "Pootjes van de week", "Voor elke dag waarop de hele routine gedaan is, krijg je een pootje. Zeven op een rij? Dan geeft Kwispel een feestje.", False),
   ("🪄", "", "Zorgplan in een paar vragen", "Vul de naam en soort van je eerste dier in. Kwispel stelt een paar korte vragen, zoals ‘Wanneer is Bommel voor het laatst ontwormd?’, en zet ontworming, vlooien, vaccinaties en de dagelijkse routine meteen klaar.", False),
   ("📰", "sage", "Kwispel heeft nieuws", "Afspraken, voer dat bijna op is, een nieuwe mijlpaal of een seizoenstip: alles in één stapel kaartjes op Vandaag, om doorheen te vegen.", False),
   ("👋", "amber", "Seintje als er iets openstaat", "Nog niks afgevinkt aan het eind van de dag, of een paar dagen niet geweest? Kwispel stuurt een vriendelijk seintje. Uitzetten kan in Instellingen.", False),
   ("🗓️", "", "Afspraken", "Dierenarts, trimsalon of pension: met een herinnering vooraf en in één tik in je agenda.", False),
   ("🩺", "sage", "Spreekkamer", "Alles wat de dierenarts wil zien op één rustig scherm, met de vragen die je vooraf opschreef om af te vinken.", False),
   ("💶", "amber", "Kosten", "Zie wat je dieren kosten, per maand en per soort.", False),
   ("🏅", "sage", "Mijlpalen", "17 glimmende badges per dier om te verdienen, in een eigen prijzenkast.", False),
   ("🤝", "", "Oppas-modus", "Stuur de oppas een uitnodiging via WhatsApp of laat een QR-code scannen. Geen code, geen account: de oppas ziet alleen wat er vandaag moet gebeuren, en jij krijgt een seintje als er iets is afgevinkt. Na de laatste dag wist de app alles vanzelf.", False),
   ("📲", "amber", "Snelkoppelingen", "Houd het icoon ingedrukt voor Noteren, Vandaag of je dierenarts bellen.", False),
   ("🥣", "amber", "Voerlijst", "Vul in hoe groot de zak is en hoeveel je dier per dag eet. Je ziet hoeveel dagen het nog duurt en krijgt op tijd een seintje om nieuw voer te halen.", False),
   ("📦", "sage", "Voorraad medicijnen", "Houd bij hoeveel tabletten of pipetten je nog in huis hebt. Elke keer afvinken telt er één af, en je krijgt op tijd een seintje om nieuwe te halen.", False),
   ("🎬", "", "Groeifilmpje", "Van je maandfoto’s maakt Kwispel een filmpje van pup tot hond, met een deuntje naar keuze. Bewaren en delen kan met PRO.", False),
   ("🩺", "sage", "Dierenarts & kosten", "Bezoeken met reden, notities, foto’s en kosten, met het totaal van dit jaar. Je dierenarts bellen of de route openen in één tik.", False),
   ("⚖️", "amber", "Gewichtsgrafiek", "Weeg regelmatig en zie veranderingen op tijd. In kilo’s, of in grammen voor vogels.", False),
   ("🪪", "", "Paspoort & tijdlijn", "Chipnummer en gegevens als een overzichtelijk paspoortkaartje, en een tijdlijn met alles wat er gebeurde.", False),
   ("🎉", "amber", "Verjaardagen met feestkaartje", "Op de verjaardag of adoptiedag een feestkaart op Vandaag, en een vrolijk kaartje om te delen.", False),
   ("📱", "sage", "Widgets op je beginscherm", "Een groot en een klein widget met je voortgang, je dieren en wat het eerst moet. Afvinken kan direct op de widget, zonder de app te openen.", False),
   ("✈️", "", "Reischecklist", "Op vakantie met je dier? Zie in één oogopslag of chip, paspoort en rabiësvaccinatie op tijd in orde zijn.", False),
   ("📍", "", "Slimme penning", "Wie je dier vindt, scant de penning of houdt de telefoon ertegen en ziet de foto van je dier en hoe je bereikbaar bent. Deelt de vinder de locatie, dan krijg jij een melding met de plek op de kaart. Werkt met een QR-sticker of NFC-chip; de kant-en-klare penning is binnenkort te bestellen in de webshop.", False),
   ("🩺", "amber", "Klachtenmonitor", "Braken, jeuk of mank lopen? Noteer het in een paar tikken en zie alles in een kalender. Vaker dezelfde klacht in een week? Kwispel zegt het je.", False),
   ("🔎", "", "Patronen en verslag voor de dierenarts", "Kwispel zoekt naar patronen in de klachten, zoals jeuk na nieuw voer of braken vooral ’s ochtends, en maakt er een verslag van voor de dierenarts.", True),
   ("🏷️", "sage", "Halsband-QR", "Print een QR-sticker voor de penning. Wie je dier vindt, scant hem met een gewone telefooncamera en kan je meteen bellen. Je nummer staat in de code zelf, niet online.", False),
   ("📣", "", "Vermist-poster", "Is je dier zoek? Maak in een minuut een poster met foto, kenmerken en je telefoonnummer om te printen of te delen.", False),
   ("📝", "sage", "Dagboek", "Spuugde, mank, ander voer? Schrijf het op met datum en eventueel een foto. Handig als de dierenarts vraagt sinds wanneer, en de laatste notities staan ook in de PDF.", False),
   ("📸", "amber", "Elke maand een foto", "Eén foto per maand in een album van twaalf vakjes. Aan het eind van het jaar deel je een collage van hoe je dier groeide.", False),
   ("🏆", "", "Jaaroverzicht", "Hoe vaak behandeld, hoeveel bezoeken en kosten, gewicht van begin tot eind: het jaar van je dier op één deelbaar kaartje.", False),
   ("🚑", "", "Eerste hulp", "Direct je dierenarts of spoedkliniek bellen, wat je moet doen bij een noodgeval en een lijst met wat giftig is per diersoort.", False),
   ("🔍", "", "Kwispel merkt iets op", "Een rustig seintje op Vandaag als het gewicht opvallend verandert, de jaarlijkse controle eraan komt of je dier senior wordt. Uitgerekend op je telefoon, geen diagnose.", False),
   ("🕰️", "amber", "Op deze dag", "Wat deed je maatje een jaar geleden? Op Vandaag verschijnt vanzelf een maandfoto, dagboeknotitie of bezoek van dezelfde dag in een eerder jaar.", False),
   ("🎆", "", "Seizoenstips van Kwispel", "Op tijd tips voor vuurwerk (met een extra seintje op oudejaarsdag), kerst, Pasen, de klokwissel, teken, de eikenprocessierups en hitte. Met een melding aan het begin van elke periode.", False),
   ("🌈", "sage", "In herinnering", "Is je dier overleden? Zet het in herinnering: de meldingen stoppen, en er komt een rustige pagina met je eigen woorden, foto’s en dagboek.", False),
   ("💾", "amber", "Back-up in één bestand", "Alle dieren, gegevens en foto’s in één bestand. Zet het in Google Drive en zet het terug op een nieuwe telefoon.", False),
   ("📄", "", "PDF voor de dierenarts", "Een overzichtelijk document met chipnummer, vaccinaties met batchnummers, medicijnen, gewicht en recente bezoeken.", True),
   ("🧑‍🍼", "", "Overzicht voor de oppas", "Voer, karakter, medicijnen en contactgegevens in één PDF voor de oppas of het pension.", True),
   ("📷", "", "Scannen met AI", "Fotografeer het paspoort, de vaccinatiesticker, een rekening van de dierenarts of een medicijnetiket, en de gegevens worden voor je ingevuld. Jij controleert altijd eerst.", True),
   ("🧾", "", "Declaratie voor je verzekering", "Een nette declaratie met je dierenartskosten, klaar om naar je verzekering te sturen.", True),
  ],
  "spots": [
   ("today", "Vandaag", "Open de app en je weet wat er moet gebeuren",
    "Bovenaan zie je in gewone woorden wat er nog te doen is. Tik erop en de lijst van vandaag schuift omhoog, waar je alles direct afvinkt.",
    ["‘Nog te doen: 2× eten · 3× uitlaten’", "Voortgangsring: ‘3 van 15 gedaan’", "‘Deze week’ met stipjes per dier"]),
   ("routine", "Routine", "Eten en uitlaten, als een rij bubbels",
    "De dagelijkse routine staat compact op Vandaag: een bubbel per moment, met de tijd eronder. Tik als het gedaan is. De hele dag staat op een eigen pagina, met de pootjes van de week.",
    ["De eerstvolgende licht op", "Gedaan? Een groen pootje en wie het deed", "Een seintje op tijd, ook afvinken vanuit de melding"]),
   ("done", "Beloning", "Alles gedaan? Dan is het feest",
    "Elke keer dat je iets afvinkt verschijnt een pootstempel. Is alles voor vandaag klaar, dan komen er confetti en een blije Kwispel.",
    ["Afvinken met één tik, ongedaan maken kan altijd", "Je reeks: zoveel dagen op rij alles op tijd", "Kwispel, onze mascotte, viert het met je mee"]),
   ("profile", "Per dier", "Alles over je dier, in drie tabbladen",
    "Een banner in de eigen kleur van je dier, vier handige knoppen en de tabbladen Zorg, Gezondheid en Paspoort. Geen eindeloos scrollen meer.",
    ["Zorg: vaccinaties, ontworming en medicijnkuren", "Gezondheid: gewicht, dierenarts en kosten", "Paspoort: chip en gegevens als een kaartje"]),
   ("agenda", "Agenda", "De hele maand, met een stipje per dier",
    "Zie in één oogopslag wanneer welke behandeling komt. Tik op een dag en je ziet wat er gepland staat.",
    ["Verjaardagen en adoptiedagen staan er vanzelf bij", "Medicijnkuren per dag", "Een rustige dag? Dan ligt Kwispel te slapen"]),
   ("card", "Feest", "Verjaardag? Maak er een kaartje van",
    "Op de verjaardag of adoptiedag van je dier staat er een feestkaart op Vandaag. Maak in één tik een vrolijk kaartje om te delen met familie en vrienden.",
    ["Kies uit vier kleuren", "Delen via WhatsApp, Instagram of mail", "Een melding op de dag zelf, zodat je het niet vergeet"]),
  ],
  "shots_eyebrow": "Screenshots", "shots_title": "Zo ziet Kwispelboek eruit",
  "shots_lead": "Echte schermen uit de app, met voorbeelddieren.",
  "shots": [("list", "Lijst van vandaag"), ("health", "Gezondheid"), ("add", "Snel noteren"), ("party", "Verjaardagskaart")],
  "alt_pets": "Kwispelboek: Mijn dieren, een overzicht van al je huisdieren met wat er openstaat",
  "kw_eyebrow": "Kwispel", "kw_title": "Maak kennis met Kwispel",
  "kw_lead": "Onze mascotte laat zich zien op de momenten die ertoe doen.",
  "kw": [("happy", "Blij", "Als alles voor vandaag gedaan is"), ("sleeping", "Slaapt", "Op een rustige dag zonder taken"), ("curious", "Nieuwsgierig", "Als er nog iets ingevuld kan worden"), ("party", "Feest", "Op verjaardagen en adoptiedagen")],
  "pro_eyebrow": "Prijzen", "pro_title": "Gratis beginnen, PRO als je meer wilt",
  "pro_lead": "Alle logboeken, herinneringen, de gewichtsgrafiek en back-ups zijn gratis. PRO neem je per maand of per jaar en zeg je op elk moment op via Google Play.",
  "free_title": "Gratis", "free_price": "Voor altijd, zonder advertenties",
  "free_items": ["Tot 2 huisdieren", "Alle herinneringen en medicijnschema’s", "Dagelijkse routine met seintjes op tijd", "Voorraad van medicijnen en vlooienmiddel", "Agenda, widgets en feestkaartjes", "Dierenartsbezoeken, gewicht en tijdlijn", "Samen bijhouden met je huisgenoten", "Dagelijkse routine, afspraken en spreekkamer", "Kosten, mijlpalen en oppas-modus", "Voerlijst, halsband-QR, reischecklist en vermist-poster", "Dagboek, maandfoto’s en jaaroverzicht", "Eerste hulp met giftige stoffen per dier", "Op deze dag, seizoenstips en herinneringspagina", "Back-ups en 1 foto per bezoek"],
  "pro_title2": "PRO", "pro_price": "€ 2,99 per maand of € 19,99 per jaar",
  "pro_items": ["Onbeperkt aantal huisdieren", "Groeifilmpje bewaren en delen", "PDF-overzicht voor de dierenarts", "Overzicht voor de oppas of het pension", "Reischecklist als PDF", "Declaratie voor je verzekering", "Paspoort, rekening, medicijnetiket of vaccinatiesticker scannen met AI", "Onbeperkt foto’s per bezoek"],
  "faq_eyebrow": "Vragen", "faq_title": "Veelgestelde vragen",
  "faq": [
   ("Is Kwispelboek gratis?", "Ja. Je kunt gratis tot 2 dieren bijhouden met alle logboeken, herinneringen, de gewichtsgrafiek, de reischecklist, de vermist-poster en back-ups. PRO voegt onbeperkt dieren en foto’s, de PDF-overzichten en scannen met AI toe."),
   ("Heb ik een account nodig?", "Nee. Kwispelboek werkt zonder account en bewaart je gegevens op je eigen telefoon. Wil je samen met je partner of huisgenoot bijhouden? Dan koppel je jullie telefoons met een code. Die gegevens gaan versleuteld via onze server, en alleen jullie telefoons kunnen ze lezen. Scan je iets met AI, dan gaat die ene foto naar Google (zie hieronder)."),
   ("Wat gebeurt er als ik een nieuwe telefoon krijg?", "Maak in Instellingen een back-up: één bestand met alle dieren, gegevens en foto’s. Bewaar het in Google Drive of mail het naar jezelf, en zet het terug op je nieuwe telefoon."),
   ("Hoe werken de herinneringen?", "Per vaccinatie of behandeling kies je hoe ver vooraf je een melding wilt, plus een melding op de dag zelf op het tijdstip dat je instelt. Medicijnen herinneren je op elk tijdstip, met de knoppen ‘Gegeven’ en ‘Later’."),
   ("Is het alleen voor honden?", "Nee. Kwispelboek is er voor honden, katten, konijnen, vogels en andere huisdieren. Suggesties voor vaccinaties passen zich aan per diersoort, en vogels weeg je in grammen."),
   ("Wat gebeurt er met mijn foto bij scannen met AI?", "Alleen als je zelf kiest om te scannen, gaat die ene foto via onze server naar Google (Gemini) om de tekst te lezen. Onze server slaat hem niet op. Google gebruikt hem niet om zijn AI te trainen en bewaart hem maximaal 55 dagen om misbruik op te sporen. Je controleert het resultaat altijd voordat er iets wordt opgeslagen."),
   ("Wat kan ik doen als mijn dier overleden is?", "Zet je dier in herinnering via het menu op het profiel. De zorgtaken en meldingen stoppen, en je dier krijgt een eigen herinneringspagina met je eigen woorden, maandfoto’s en dagboek. Niets wordt gewist, en een dier in herinnering telt niet mee voor de 2 gratis dieren."),
   ("Geeft Kwispelboek medisch advies?", "Nee. Kwispelboek helpt je bijhouden en onthouden. Voorgestelde schema’s zijn gangbare Nederlandse standaarden, gebaseerd op de adviezen van ESCCAP (ontworming) en de KNMvD (vaccinaties). In onze gidsen op kwispelboek.app/gidsen/ staan de bronnen. Volg altijd het advies van je eigen dierenarts."),
   ("Waar kan ik Kwispelboek downloaden?", "Kwispelboek staat gratis in Google Play voor Android. In het Engels heet de app Wagbook. Een iPhone-versie staat nog niet gepland."),
  ],
  "cta_title": "Nu gratis in Google Play",
  "cta_text": "Download Kwispelboek en zet je eerste dier erin. Gratis, zonder account en zonder advertenties. Heb je een vraag of een idee? Mail ons gerust.",
  "foot_by": "Gemaakt door", "foot_privacy": "Privacy", "foot_contact": "Contact",
  "skip": "Naar de inhoud",
  "switch_label": "Taal",
 },
 "en": {
  "name": "Wagbook", "other": "nl", "path": "/en/", "privacy": "/en/privacy/",
  "title": "Wagbook – Pet health log for dogs, cats & more",
  "desc": "Vaccinations, deworming, medication and vet visits for all your pets in one place, with reminders on time. No account. Free on Google Play for Android.",
  "menu_open": "Open menu", "menu_close": "Close menu", "menu_play": "Free on Google Play",
  "nav": [("#features", "Features"), ("#screens", "Screenshots"), ("#pro", "Pricing"), ("#faq", "FAQ"), ("/en/tools/", "Tools"), ("/en/blog/", "Blog")],
  "h1": 'Wagbook – pet health log &amp; vaccination reminder app',
  "slogan": 'Care for your buddy,<br><span class="accent">without forgetting a thing</span>',
  "kw_alt": "Kwispel, the Wagbook mascot",
  "pro_month": "Wagbook PRO monthly", "pro_year": "Wagbook PRO yearly",
  "lead": "Wagbook keeps track of vaccinations, deworming, medication, vet visits and weight for all your pets and reminds you at the right moment. Tick things off with a paw stamp, see a calendar with a colour per pet and get confetti when everything is done. No account needed. Your data lives on your phone; only sharing with your household and AI scans go encrypted through our server.",
  "soon_small": "GET IT ON", "soon": "Google Play", "hl": "en", "see_features": "See the features",
  "notify": "Question or idea? Mail us", "notify_subject": "Question about Wagbook",
  "badges": ["Free to use", "No account", "No ads"],
  "alt_today": "Wagbook: the Today screen with what is still to do, your pets and the daily routine",
  "alt_profile": "Wagbook: a dog's profile with the tabs Care, Health and Passport",
  "trust": [("🔒", "No account needed"), ("🚫", "No ads, no tracking"), ("🐾", "Dogs, cats, rabbits, birds & more"), ("🌍", "English & Dutch")],
  "feat_eyebrow": "Features", "feat_title": "Everything for your pet’s health, in one place",
  "feat_lead": "For owners who want peace of mind: nothing forgotten, everything at hand, and a little fun along the way.",
  "reasons": [
   ("🔔", "", "Never forget a vaccination or deworming again", "Reminders for vaccinations, deworming, flea and tick treatments and medication, as far ahead as you like."),
   ("☀️", "amber", "Every day at a glance", "At the top you see right away what is still to do, for all your pets together. Tap it for the whole list and tick things off with one tap."),
   ("💊", "sage", "Medication and courses under control", "Daily, ongoing or as a course, with a reminder at the right time and a dose counter."),
   ("🩺", "", "Everything at hand at the vet", "Visits, costs, weight chart and passport details in one place. With PRO as a PDF too."),
   ("👨‍👩‍👧", "amber", "Together with your household", "Link phones with a code. What one of you ticks off, the other sees too, encrypted and without an account."),
   ("🎁", "sage", "Free and without ads", "Up to 2 pets for free, no account. PRO for more pets, PDFs and AI scanning."),
  ],
  "all_feats": "See all {n} features",
  "video_eyebrow": "Video", "video_title": "Your pet comes alive on your screen", "video_more": "More about the video",
  "reviews_eyebrow": "Reviews", "reviews_title": "What pet owners say",
  "features": [
   ("☀️", "", "Today at a glance", "At the top it says what is still to do, like ‘Still to do: 2× food · 3× walk’. Tap it for the list of today. Below, ‘To do now’ with the most important first and a strip with the whole week. For all your pets together.", False),
   ("🐾", "amber", "Ticking off is a treat", "Tap ✓ and a paw stamp appears. All done? Then there’s confetti and a happy Kwispel, and you keep your streak going.", False),
   ("➕", "", "Log anything with one button", "The big yellow + in the middle: vaccination, medicine, weight, vet visit, diary, monthly photo or passport scan. Choose what, choose for whom, done.", False),
   ("🔔", "", "Reminders on time", "Vaccinations, deworming and flea & tick treatments with repeat schedules. A reminder in advance and on the day itself.", False),
   ("📅", "sage", "Monthly calendar", "Coloured dots per pet show what’s coming when, with birthdays and adoption days included.", False),
   ("🎨", "amber", "A colour for every pet", "Choose from eight colours. It shows up everywhere: on the card, in the calendar and on the tasks.", False),
   ("🖍️", "sage", "Your colours", "Choose from five colour themes for the whole app, from ocean blue to coral.", False),
   ("💊", "sage", "Medication & courses", "Dose with − and +, times of day, ongoing or as a course. Little blocks show how far along the course is.", False),
   ("👨‍👩‍👧", "", "Share with your household", "Link your partner’s, housemate’s or sitter’s phone with a code. What one of you ticks off, the other sees too. Encrypted, no account; photos stay on your own phone.", False),
   ("🍽️", "amber", "Daily routine in bubbles", "Food, walks and the litter box sit as a row of round bubbles on Today. Tap a circle when it’s done; the whole day has its own page. You get a heads-up on time, and tapping Done in the notification ticks it off without opening the app. With Share with your household, everyone sees who already fed the dog.", False),
   ("🐾", "sage", "Paws of the week", "A paw for every day the whole routine was done. Seven in a row? Kwispel throws a little party.", False),
   ("🪄", "", "A care plan in a few questions", "Enter your first pet’s name and species. Kwispel asks a few quick questions, like ‘When was Max last dewormed?’, and sets up deworming, fleas, vaccinations and the daily routine right away.", False),
   ("📰", "sage", "Kwispel has news", "Appointments, food running low, a new milestone or a seasonal tip: all in one stack of cards on Today, to swipe through.", False),
   ("👋", "amber", "A nudge when something is open", "Nothing ticked off by the evening, or away for a few days? Kwispel sends a friendly nudge. You can turn it off in Settings.", False),
   ("🗓️", "", "Appointments", "Vet, groomer or kennel: with a reminder beforehand and added to your calendar in one tap.", False),
   ("🩺", "sage", "Vet room", "Everything the vet wants to see on one calm screen, with the questions you wrote down beforehand to tick off.", False),
   ("💶", "amber", "Costs", "See what your pets cost, per month and per kind.", False),
   ("🏅", "sage", "Milestones", "17 shiny badges per pet to earn, in their own trophy cabinet.", False),
   ("🤝", "", "Sitter mode", "Send the sitter an invitation on WhatsApp or let them scan a QR code. No code, no account: the sitter sees just what needs doing today, and you get a heads-up when something is ticked off. After the last day, the app clears everything by itself.", False),
   ("📲", "amber", "Shortcuts", "Press and hold the icon for Log, Today or calling your vet.", False),
   ("🥣", "amber", "Food list", "Enter the bag size and how much your pet eats per day. See how many days are left and get a heads-up in time to buy new food.", False),
   ("📦", "sage", "Medicine supply", "Keep track of how many tablets or pipettes you have at home. Every tick takes one off, and you get a heads-up in time to get more.", False),
   ("🎬", "", "Growth film", "Kwispel turns your monthly photos into a little film from puppy to dog, with a tune you pick. Save and share it with PRO.", False),
   ("🩺", "sage", "Vet & costs", "Visits with reason, notes, photos and costs, with this year’s total. Call your vet or get directions in one tap.", False),
   ("⚖️", "amber", "Weight chart", "Weigh regularly and spot changes early. In kilos, or in grams for birds.", False),
   ("🪪", "", "Passport & timeline", "Microchip number and details as a tidy passport card, and a timeline of everything that happened.", False),
   ("🎉", "amber", "Birthdays with a party card", "On a birthday or adoption day a party card on Today, and a cheerful card to share.", False),
   ("📱", "sage", "Home screen widgets", "A large and a small widget with your progress, your pets and what comes first. Tick things off right on the widget, without opening the app.", False),
   ("✈️", "", "Travel checklist", "Going abroad with your pet? See at a glance whether microchip, passport and rabies vaccination are in order in time.", False),
   ("📍", "", "Smart tag", "Whoever finds your pet scans the tag or holds their phone to it and sees your pet's photo and how to reach you. If they share the location, you get an alert with the spot on the map. Works with a QR sticker or NFC chip; the ready-made tag will soon be available in our web shop.", False),
   ("🩺", "amber", "Symptom tracker", "Vomiting, itching or limping? Log it in a few taps and see it all in a calendar. The same symptom several times in a week? Kwispel tells you.", False),
   ("🔎", "", "Patterns and a report for the vet", "Kwispel looks for patterns in the symptoms, like itching after a new food or vomiting mostly in the morning, and turns them into a report for the vet.", True),
   ("🏷️", "sage", "Collar QR", "Print a QR sticker for the tag. Whoever finds your pet scans it with any phone camera and can call you straight away. Your number is inside the code, not online.", False),
   ("📣", "", "Missing poster", "Pet gone missing? Make a poster with photo, markings and your phone number in a minute, to print or share.", False),
   ("📝", "sage", "Diary", "Threw up, limping, new food? Write it down with a date and a photo if you like. Handy when the vet asks since when, and recent notes are included in the PDF.", False),
   ("📸", "amber", "A photo every month", "One photo a month in an album of twelve tiles. At the end of the year, share a collage of how your pet grew.", False),
   ("🏆", "", "Year in review", "How often treated, how many visits and what they cost, weight from start to finish: your pet’s year on one card to share.", False),
   ("🚑", "", "First aid", "Call your vet or emergency clinic straight away, what to do in an emergency and a list of what is toxic per species.", False),
   ("🔍", "", "Kwispel noticed something", "A calm heads-up on Today when the weight changes noticeably, the yearly check-up is due or your pet turns senior. Worked out on your phone, never a diagnosis.", False),
   ("🕰️", "amber", "On this day", "What was your buddy up to a year ago? A monthly photo, diary note or vet visit from the same day in an earlier year appears on Today.", False),
   ("🎆", "", "Seasonal tips from Kwispel", "Timely tips for fireworks (with an extra heads-up on New Year’s Eve), Christmas, Easter, the clock change, ticks, oak processionary caterpillars and heat. With a reminder at the start of each period.", False),
   ("🌈", "sage", "In loving memory", "Has your pet passed away? Keep them in memory: reminders stop, and they get a calm page with your own words, photos and diary.", False),
   ("💾", "amber", "Backup in one file", "All pets, records and photos in one file. Keep it in Google Drive and restore it on a new phone.", False),
   ("📄", "", "PDF for the vet", "A clear overview with microchip number, vaccinations with batch numbers, medication, weight and recent visits.", True),
   ("🧑‍🍼", "", "Pet sitter overview", "Food, character, medication and contact details in one PDF for the sitter or boarding kennel.", True),
   ("📷", "", "Scan with AI", "Photograph the pet passport, the vaccine sticker, a vet invoice or a medicine label, and the details are filled in for you. You always check first.", True),
   ("🧾", "", "Insurance claim", "A tidy claim with your vet costs, ready to send to your insurer.", True),
  ],
  "spots": [
   ("today", "Today", "Open the app and you know what to do",
    "At the top it says in plain words what is still to do. Tap it and the list of today slides up, where you tick everything off right away.",
    ["‘Still to do: 2× food · 3× walk’", "Progress ring: ‘3 of 15 done’", "‘This week’ with a dot per pet"]),
   ("routine", "Routine", "Food and walks, as a row of bubbles",
    "The daily routine sits compactly on Today: a bubble per moment, with the time underneath. Tap when it’s done. The whole day has its own page, with the paws of the week.",
    ["The next one lights up", "Done? A green paw and who did it", "A heads-up on time, tick it off from the notification too"]),
   ("done", "Reward", "All done? Time to celebrate",
    "Every time you tick something off, a paw stamp appears. When everything for today is done, there’s confetti and a happy Kwispel.",
    ["Tick off in one tap, undo any time", "Your streak: so many days in a row, all on time", "Kwispel, our mascot, celebrates with you"]),
   ("profile", "Per pet", "Everything about your pet, in three tabs",
    "A banner in your pet’s own colour, four handy buttons and the tabs Care, Health and Passport. No more endless scrolling.",
    ["Care: vaccinations, deworming and medication courses", "Health: weight, vet and costs", "Passport: microchip and details as a card"]),
   ("agenda", "Calendar", "The whole month, with a dot per pet",
    "See at a glance when each treatment is due. Tap a day to see what’s planned.",
    ["Birthdays and adoption days added automatically", "Medication courses per day", "A quiet day? Kwispel takes a nap"]),
   ("card", "Party", "Birthday? Make it a card",
    "On your pet’s birthday or adoption day there’s a party card on Today. Make a cheerful card in one tap to share with family and friends.",
    ["Choose from four colours", "Share via WhatsApp, Instagram or email", "A reminder on the day, so you never forget"]),
  ],
  "shots_eyebrow": "Screenshots", "shots_title": "See Wagbook in action",
  "shots_lead": "Real screens from the app, with example pets.",
  "shots": [("list", "List of today"), ("health", "Health"), ("add", "Quick log"), ("party", "Birthday card")],
  "alt_pets": "Wagbook: My pets, an overview of all your pets with what is still open",
  "kw_eyebrow": "Kwispel", "kw_title": "Meet Kwispel",
  "kw_lead": "Our mascot shows up at the moments that matter.",
  "kw": [("happy", "Happy", "When everything for today is done"), ("sleeping", "Sleeping", "On a quiet day without tasks"), ("curious", "Curious", "When there’s still something to fill in"), ("party", "Party", "On birthdays and adoption days")],
  "pro_eyebrow": "Pricing", "pro_title": "Free to start, PRO when you need more",
  "pro_lead": "All logs, reminders, the weight chart and backups are free. PRO is available monthly or yearly, and you can cancel anytime in Google Play.",
  "free_title": "Free", "free_price": "Forever, without ads",
  "free_items": ["Up to 2 pets", "All reminders and medication schedules", "Daily routine with on-time reminders", "Supply of medicine and flea treatment", "Calendar, widgets and party cards", "Vet visits, weight and timeline", "Share with your household", "Daily routine, appointments and vet room", "Costs, milestones and sitter mode", "Food list, collar QR, travel checklist and missing poster", "Diary, monthly photos and year in review", "First aid with toxic foods per pet", "On this day, seasonal tips and memorial page", "Backups and 1 photo per visit"],
  "pro_title2": "PRO", "pro_price": "€2.99 a month or €19.99 a year",
  "pro_items": ["Unlimited pets", "Save and share the growth film", "PDF overview for the vet", "Overview for the pet sitter or kennel", "Travel checklist as PDF", "Insurance claim for your insurer", "Scan a passport, invoice, medicine label or vaccine sticker with AI", "Unlimited photos per visit"],
  "faq_eyebrow": "FAQ", "faq_title": "Frequently asked questions",
  "faq": [
   ("Is Wagbook free?", "Yes. You can keep up to 2 pets for free with all logs, reminders, the weight chart, the travel checklist, the missing poster and backups. PRO adds unlimited pets and photos, the PDF overviews and AI scanning."),
   ("Do I need an account?", "No. Wagbook works without an account and keeps your data on your own phone. Want to keep track together with your partner or housemate? Link your phones with a code. That data travels encrypted through our server, and only your phones can read it. If you scan something with AI, that one photo goes to Google (see below)."),
   ("What happens when I get a new phone?", "Make a backup in Settings: one file with all pets, records and photos. Keep it in Google Drive or email it to yourself, and restore it on your new phone."),
   ("How do the reminders work?", "For each vaccination or treatment you choose how far in advance you want a reminder, plus one on the day itself at the time you set. Medication reminds you at every time of day, with ‘Given’ and ‘Later’ buttons."),
   ("Is it only for dogs?", "No. Wagbook is for dogs, cats, rabbits, birds and other pets. Vaccination suggestions adapt to the species, and birds are weighed in grams."),
   ("What happens to my photo when I scan with AI?", "Only when you choose to scan, that one photo goes through our server to Google (Gemini) to read the text. Our server does not store it. Google does not use it to train its AI and keeps it for at most 55 days to detect abuse. You always check the result before anything is saved."),
   ("What can I do when my pet has passed away?", "Keep your pet in memory from the menu on their profile. Care tasks and reminders stop, and your pet gets a memorial page of their own with your words, monthly photos and diary. Nothing is deleted, and a pet in memory doesn’t count towards the 2 free pets."),
   ("Does Wagbook give medical advice?", "No. Wagbook helps you keep track and remember. Suggested schedules are common Dutch defaults, based on the advice of ESCCAP (deworming) and the Dutch veterinary association KNMvD (vaccinations). Our guides at wagbook.app/guides/ list the sources. Always follow the advice of your own vet."),
   ("Where can I download Wagbook?", "Wagbook is free on Google Play for Android. In Dutch the app is called Kwispelboek. An iPhone version is not planned yet."),
  ],
  "cta_title": "Free on Google Play now",
  "cta_text": "Download Wagbook and add your first pet. Free, no account and no ads. Got a question or an idea? Feel free to mail us.",
  "foot_by": "Made by", "foot_privacy": "Privacy", "foot_contact": "Contact",
  "skip": "Skip to content",
  "switch_label": "Language",
 },
}

PRIVACY = {
 "nl": {
  "title": "Privacybeleid – Kwispelboek",
  "desc": "Privacybeleid van Kwispelboek, het huisdier-logboek van Grounded Studio. Geen account, geen advertenties, geen tracking. Je gegevens staan op je telefoon.",
  "h1": "Privacybeleid",
  "meta": f"Laatst bijgewerkt: {UPDATED['nl']} · Grounded Studio, Nederland",
  "summary": "Kort gezegd: wat je invoert staat op je eigen telefoon. Alleen als je zelf kiest voor Samen bijhouden, gaan je gegevens versleuteld naar onze server; wij kunnen ze niet lezen. En alleen als je zelf iets scant met AI, gaat die ene foto naar Google. Maak je een slimme penning, dan staat de vinderspagina van je dier online. Geen account, geen advertenties, geen tracking.",
  "sections": [
   ("Wie zijn wij", ["Kwispelboek (in het Engels: Wagbook) is een app van Grounded Studio uit Nederland. Voor vragen over privacy kun je mailen naar <a href=\"mailto:%s\">%s</a>." % (MAIL, MAIL)]),
   ("Opgeslagen op je telefoon", ["Je hebt geen account nodig. Alles wat je invoert, zoals dieren, vaccinaties, medicijnen, dierenartsbezoeken, gewicht, reizen, foto’s en je eigen naam en telefoonnummer, wordt op deze telefoon opgeslagen. Gebruik je Samen bijhouden en scannen met AI niet, dan gaat er niets naar ons toe."]),
   ("Samen bijhouden (optioneel)", ["Als je zelf kiest om telefoons te koppelen, stuurt de app je dieren, taken, medicijnen, gewicht, dierenartsbezoeken, reizen, voer en dagboek naar onze server (Cloudflare, in Europa), zodat je andere telefoons ze kunnen ophalen. Alles wordt op je telefoon versleuteld (AES-256) met een sleutel die alleen in jullie koppelcode zit. Wij en Cloudflare kunnen de inhoud dus niet lezen. De server bewaart per regel alleen een willekeurige id, het tijdstip van de wijziging en het versleutelde blok. Foto’s, je instellingen en meldingen blijven op elke telefoon apart en gaan nooit naar de server.", "Nodig je een oppas uit met een link, dan staat de koppelcode in de link achter het #-teken. Dat deel stuurt een browser nooit naar onze website. Installeert de oppas de app via die link, dan geeft Google Play de uitnodiging één keer door aan de app, zodat de oppas geen code hoeft in te typen. Wij krijgen daar niets van te zien."]),
   ("Geen advertenties, geen tracking", ["De app toont geen advertenties, bevat geen analytics of tracking en gebruikt geen advertentie-ID."]),
   ("Herinneringen en widget", ["Herinneringen worden op je telefoon zelf ingepland. De widget op je beginscherm toont gegevens uit de app op je eigen telefoon. Daarvoor wordt niets naar ons verstuurd."]),
   ("Delen en PDF’s", ["Een PDF (bijvoorbeeld voor de dierenarts of de oppas), een vermist-poster of een back-upbestand gaat alleen naar de plek waar jij het zelf naartoe stuurt of opslaat. Staat de Android-back-up aan in je telefooninstellingen, dan kan Android ook een kopie van de app-gegevens in je eigen Google-account bewaren."]),
   ("Scannen met AI (optioneel, PRO)", ["Alleen als je zelf kiest om een dierenpaspoort, vaccinatiesticker, rekening of medicijnetiket te scannen, gaat die ene foto via een beveiligde verbinding naar onze server (Cloudflare) en van daar naar Google (de betaalde Gemini API) om de tekst te lezen. Onze server slaat de foto niet op. Google gebruikt gegevens uit de betaalde Gemini API niet om zijn producten te verbeteren en bewaart ze maximaal 55 dagen om misbruik op te sporen (<a href='https://ai.google.dev/gemini-api/docs/usage-policies' rel='noopener'>voorwaarden van Google</a>). Je controleert het resultaat altijd voordat er iets wordt opgeslagen. Voordat je voor het eerst scant, vraagt de app je toestemming."]),
   ("Slimme penning (optioneel)", ["Alleen als je zelf een slimme penning aanmaakt of koppelt, zet de app een vinderspagina op onze server (Cloudflare, in Europa). Op die pagina staat wat een vinder nodig heeft: de naam, soort en foto van je dier, je notitie voor de vinder, je voornaam en, alleen als je dat zelf aanzet, je telefoonnummer. Iedereen met de code of de penning kan die pagina zien; dat is de bedoeling.", "Opent iemand de pagina, dan noteren we alleen het tijdstip. De locatie van een vinder slaan we alleen op als de vinder zelf op de knop drukt om die te delen, samen met het bericht en nummer als de vinder die invult. Die meldingen zie alleen jij in de app, en ze worden na 30 dagen automatisch gewist. Wij volgen je dier niet: de penning heeft geen GPS en zendt niets uit.", "Koppel je de penning los in de app, dan wissen we meteen de pagina en alle meldingen. Een gekochte penning blijft daarna bestaan zonder gegevens, zodat hij later opnieuw gekoppeld kan worden."]),
   ("Aankopen", ["Kwispelboek PRO koop je via Google Play. Google regelt de betaling; de app krijgt alleen te zien of PRO actief is. Wij ontvangen geen betaalgegevens."]),
   ("Toestemmingen", ["De app vraagt alleen wat nodig is: toestemming voor meldingen (herinneringen), internet (scannen met AI, aankopen, Samen bijhouden en de slimme penning) en NFC (alleen om een penning te lezen of te beschrijven als je hem tegen je telefoon houdt). Foto’s maak of kies je via de standaardcamera en fotokiezer van Android; de app krijgt alleen de foto die jij kiest."]),
   ("Deze website", ["We tellen bezoeken aan kwispelboek.app met Cloudflare Web Analytics, zonder cookies: welke pagina is bekeken, van welke site je kwam, browser, type apparaat, land en hoe snel de pagina laadde. Cloudflare gebruikt geen cookies of fingerprinting en maakt geen profiel van je; wij zien alleen totalen. Dit gaat over de website, niet over de app."]),
   ("Je gegevens verwijderen", ["<strong>Op je telefoon:</strong> via Instellingen → Alle gegevens verwijderen wis je alles van deze telefoon. De app verwijderen doet hetzelfde.", "<strong>Op de server (Samen bijhouden):</strong> open Kwispelboek, ga naar Instellingen → Samen bijhouden en kies <em>Stoppen met delen</em>. Deze telefoon wordt dan ontkoppeld. Stopt de laatste gekoppelde telefoon, dan wissen we meteen alle gegevens van jullie huishouden van de server. Huishoudens die ruim een jaar niet gebruikt zijn, wissen we automatisch.", "<strong>Liever per mail?</strong> Stuur je koppelcode naar <a href=\"mailto:%s\">%s</a> met de vraag om je gegevens te wissen. We wissen dan binnen 30 dagen het hele huishouden van de server. Er worden geen gegevens bewaard." % (MAIL, MAIL)], "wissen"),
   ("Kinderen", ["Kwispelboek is niet speciaal voor kinderen gemaakt en vraagt niemand om persoonsgegevens."]),
   ("Wijzigingen", ["Als dit beleid verandert, passen we de datum bovenaan aan. Bij belangrijke wijzigingen melden we dat ook in de app."]),
  ],
  "back": "← Terug naar Kwispelboek",
 },
 "en": {
  "title": "Privacy policy – Wagbook",
  "desc": "Privacy policy of Wagbook (Kwispelboek), the pet health log by Grounded Studio. No account, no ads, no tracking. Your data lives on your phone.",
  "h1": "Privacy policy",
  "meta": f"Last updated: {UPDATED['en']} · Grounded Studio, the Netherlands",
  "summary": "In short: what you enter lives on your own phone. Only if you choose Share with your household does your data go to our server, encrypted; we cannot read it. And only if you scan something with AI does that one photo go to Google. If you make a smart tag, your pet's finder page is online. No account, no ads, no tracking.",
  "sections": [
   ("Who we are", ["Wagbook (Kwispelboek in Dutch) is an app by Grounded Studio from the Netherlands. For privacy questions, email <a href=\"mailto:%s\">%s</a>." % (MAIL, MAIL)]),
   ("Stored on your phone", ["You don’t need an account. Everything you enter, such as pets, vaccinations, medication, vet visits, weights, trips, photos and your own name and phone number, is stored on this phone. If you don’t use Share with your household or AI scanning, nothing is sent to us."]),
   ("Share with your household (optional)", ["If you choose to link phones, the app sends your pets, tasks, medication, weights, vet visits, trips, food and diary to our server (Cloudflare, in Europe) so your other phones can fetch them. Everything is encrypted on your phone (AES-256) with a key that only exists in your household code. So we and Cloudflare cannot read the contents. Per item the server only keeps a random id, the time of the change and the encrypted block. Photos, your settings and reminders stay separate on each phone and never go to the server.", "If you invite a sitter with a link, the household code sits in the link after the # sign. A browser never sends that part to our website. If the sitter installs the app through that link, Google Play passes the invitation on to the app once, so the sitter doesn’t have to type a code. We don’t see any of it."]),
   ("No ads, no tracking", ["The app shows no ads, contains no analytics or tracking, and does not use the advertising ID."]),
   ("Reminders and widget", ["Reminders are scheduled on your phone itself. The home screen widget shows data from the app on your own phone. Nothing is sent to us for this."]),
   ("Sharing and PDFs", ["A PDF (for example for the vet or a pet sitter), a missing poster or a backup file goes only where you send or save it yourself. If Android backup is switched on in your phone settings, Android may also keep a copy of the app data in your own Google account."]),
   ("Scanning with AI (optional, PRO)", ["Only when you choose to scan a pet passport, vaccine sticker, invoice or medicine label, that one photo is sent over a secure connection to our server (Cloudflare) and from there to Google (the paid Gemini API) to read the text. Our server does not store the photo. Google does not use data from the paid Gemini API to improve its products and keeps it for at most 55 days to detect abuse (<a href='https://ai.google.dev/gemini-api/docs/usage-policies' rel='noopener'>Google’s terms</a>). You always check the result before anything is saved. The app asks for your consent before your first scan."]),
   ("Smart tag (optional)", ["Only if you create or link a smart tag yourself does the app put a finder page on our server (Cloudflare, in Europe). That page shows what a finder needs: your pet's name, species and photo, your note for the finder, your first name and, only if you turn it on, your phone number. Anyone with the code or the tag can see that page; that's the point.", "When someone opens the page, we only record the time. We only store a finder's location when the finder taps the button to share it, together with the message and number if the finder fills them in. Only you see those alerts in the app, and they are deleted automatically after 30 days. We don't track your pet: the tag has no GPS and transmits nothing.", "Unlink the tag in the app and we delete the page and all alerts right away. A bought tag then stays without any data, so it can be linked again later."]),
   ("Purchases", ["Wagbook PRO is bought through Google Play. Google handles the payment; the app only learns whether PRO is active. We receive no payment details."]),
   ("Permissions", ["The app only asks for what it needs: permission for notifications (reminders), internet (AI scanning, purchases, Share with your household and the smart tag) and NFC (only to read or write a tag when you hold it to your phone). You take or pick photos through Android’s standard camera and photo picker; the app only receives the photo you choose."]),
   ("This website", ["We count visits to wagbook.app and kwispelboek.app with Cloudflare Web Analytics, without cookies: which page was viewed, the site you came from, browser, device type, country and how fast the page loaded. Cloudflare does not use cookies or fingerprinting and does not build a profile of you; we only see totals. This is about the website, not the app."]),
   ("Deleting your data", ["<strong>On your phone:</strong> Settings → Delete all data removes everything from this phone. Uninstalling the app does the same.", "<strong>On the server (Share with your household):</strong> open Wagbook, go to Settings → Share with your household and choose <em>Stop sharing</em>. This phone is then unlinked. When the last linked phone stops, we immediately delete all of your household’s data from the server. Households unused for more than a year are deleted automatically.", "<strong>Prefer email?</strong> Send your household code to <a href=\"mailto:%s\">%s</a> asking us to delete your data. We delete the whole household from the server within 30 days. No data is kept." % (MAIL, MAIL)], "delete"),
   ("Children", ["Wagbook is not made specifically for children and does not ask anyone for personal data."]),
   ("Changes", ["If this policy changes, we update the date at the top. Important changes are also announced in the app."]),
  ],
  "back": "← Back to Wagbook",
 },
}


def head(lang, title, desc, path, alt_path, og, extra=""):
    # Drop " | brand" when the full title would get cut off in search results
    if len(title) > 60 and " | " in title:
        title = title.rsplit(" | ", 1)[0]
    other = T[lang]["other"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<link rel="alternate" hreflang="{lang}" href="{DOMAIN}{path}">
<link rel="alternate" hreflang="{other}" href="{DOMAIN}{alt_path}">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}{alt_path if lang == 'nl' else path}">
<meta name="theme-color" content="#F2F6F9">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/nunito-black.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/nunito-semibold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{T[lang]['name']}">
<meta property="og:locale" content="{'nl_NL' if lang == 'nl' else 'en_US'}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{DOMAIN}/assets/img/og-{og}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{extra}<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "fd857a6afd0c4ecdbaa74eafc299b943"}}'></script><!-- End Cloudflare Web Analytics -->
</head>
"""


def menu_links(lang, home):
    """Everything in the mobile menu: the home page sections, then the other pages."""
    t = T[lang]
    items = [(h if home else t["path"] + h, l) for h, l in t["nav"] if h.startswith("#")]
    items += [
        (guides.TX[lang]["path"], guides.TX[lang]["name"]),
        (BLOG_T[lang]["path"], "Blog"),
        (extra.TX[lang]["tools_path"], extra.TX[lang]["tools"]),
        (extra.TX[lang]["species_path"], extra.TX[lang]["species"]),
        (extra.TX[lang]["lists_path"], extra.TX[lang]["lists"]),
        (tag_page.TX[lang]["path"], tag_page.TX[lang]["menu"]),
        ("/video/" if lang == "nl" else "/en/video/", "Video"),
    ]
    return items


def header(lang, path_here, path_other, nav=True):
    t = T[lang]
    links = "".join(f'<a href="{h}">{escape(l)}</a>' for h, l in t["nav"]) if nav else ""
    menu = "".join(f'<a href="{h}">{escape(l)}</a>' for h, l in menu_links(lang, nav))
    play = f'<a class="btn btn-primary menu-play" href="{PLAY_URL}&amp;hl={t["hl"]}" rel="noopener">{escape(t["menu_play"])}</a>'
    nl_href, en_href = (path_here, path_other) if lang == "nl" else (path_other, path_here)
    cur_nl = ' aria-current="true"' if lang == "nl" else ""
    cur_en = ' aria-current="true"' if lang == "en" else ""
    return f"""<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top" id="top">
  <div class="wrap">
    <a class="brand" href="{t['path']}"><img src="/assets/img/icon.webp" alt="" width="36" height="36">{t['name']}</a>
    <nav class="nav" aria-label="Menu">{links}</nav>
    <div class="lang" role="group" aria-label="{t['switch_label']}"><a href="{nl_href}" hreflang="nl" lang="nl"{cur_nl}>NL</a><a href="{en_href}" hreflang="en" lang="en"{cur_en}>EN</a></div>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="{escape(t['menu_open'])}" data-open="{escape(t['menu_open'])}" data-close="{escape(t['menu_close'])}"><span></span><span></span><span></span></button>
  </div>
  <nav class="menu" id="menu" aria-label="Menu" hidden>{menu}{play}</nav>
</header>
"""


def crumbs(lang, trail):
    """trail: [(name, path), ...] from home to the current page. Returns (html, json-ld script)."""
    items = []
    for i, (name, path) in enumerate(trail):
        last = i == len(trail) - 1
        items.append(f'<li><span aria-current="page">{escape(name)}</span></li>' if last
                     else f'<li><a href="{path}">{escape(name)}</a></li>')
    html = f'<nav class="crumbs" aria-label="{"Kruimelpad" if lang == "nl" else "Breadcrumb"}"><ol>{"".join(items)}</ol></nav>'
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": DOMAIN + path} for i, (name, path) in enumerate(trail)]}
    return html, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'


def footer(lang):
    t = T[lang]
    return f"""<footer>
  <div class="wrap">
    <span>© 2026 {t['name']} · {t['foot_by']} <a href="https://grounded-studio.app/">Grounded Studio</a></span>
    <nav aria-label="Footer"><a href="{tag_page.TX[lang]['path']}">{tag_page.TX[lang]['menu']}</a><a href="{guides.TX[lang]['path']}">{guides.TX[lang]['name']}</a><a href="{BLOG_T[lang]['path']}">Blog</a><a href="{extra.TX[lang]['tools_path']}">{extra.TX[lang]['tools']}</a><a href="{extra.TX[lang]['species_path']}">{extra.TX[lang]['species']}</a><a href="{extra.TX[lang]['lists_path']}">{extra.TX[lang]['lists']}</a><a href="{'/video/' if lang == 'nl' else '/en/video/'}">Video</a><a href="{t['privacy']}">{t['foot_privacy']}</a><a href="mailto:{MAIL}">{t['foot_contact']}</a><a href="https://grounded-studio.app/">Grounded Studio</a><a href="https://linktr.ee/grounded_studio">{'Alle links' if lang == 'nl' else 'All links'}</a></nav>
  </div>
</footer>
<script>
(function(){{var b=document.querySelector('.menu-btn'),m=document.getElementById('menu');if(!b||!m)return;
function set(o){{b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?b.dataset.close:b.dataset.open);m.hidden=!o;document.documentElement.classList.toggle('menu-open',o)}}
b.addEventListener('click',function(){{set(b.getAttribute('aria-expanded')!=='true')}});
m.addEventListener('click',function(e){{if(e.target.closest('a'))set(false)}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')set(false)}});
window.addEventListener('resize',function(){{if(window.innerWidth>820)set(false)}});}})();
</script>
<script>
(function(){{var h=document.getElementById('top');function s(){{h.classList.toggle('scrolled',window.scrollY>8)}}s();window.addEventListener('scroll',s,{{passive:true}});
try{{document.querySelectorAll('.lang a').forEach(function(a){{a.addEventListener('click',function(){{localStorage.setItem('kb-lang',a.getAttribute('hreflang'))}})}})}}catch(e){{}}}})();
</script>
</body>
</html>
"""


def phone(img, alt, cls="", w=540, h=1205, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<div class="phone {cls}"><img src="/assets/img/{img}.webp" alt="{escape(alt)}" width="{w}" height="{h}" {load} decoding="async"></div>'


def home_guides(lang):
    """Homepage block linking every guide, species page and checklist (internal links for indexing)."""
    ex = sys.modules["extra"]
    gt = guides.TX[lang]
    head = {"nl": ("Gidsen", "Antwoorden voor baasjes", "Heldere antwoorden over vaccineren, ontwormen, vlooien en meer, met de bron erbij.", "Per diersoort", "Checklists", "Alle gidsen"),
            "en": ("Guides", "Answers for pet owners", "Clear answers about vaccinations, deworming, fleas and more, with the source included.", "Per species", "Checklists", "All guides")}[lang]
    cards = "".join(f'<a class="post-card" href="{guides.p_guide(lang, g)}"><span class="post-ico" aria-hidden="true">{g["emoji"]}</span>'
                    f'<h3 style="margin:0;font-size:1.05rem">{escape(g[lang]["h1"])}</h3><span class="post-meta">{gt["open"]} →</span></a>'
                    for g in guides.GUIDES)
    sp = " · ".join(f'<a href="{ex.p_species(lang, s_)}">{s_["emoji"]} {escape(s_[lang]["h1"])}</a>' for s_ in ex.SPECIES)
    cl = " · ".join(f'<a href="{ex.p_list(lang, c)}">{c["emoji"]} {escape(c[lang]["h1"])}</a>' for c in ex.CHECKLISTS)
    return f"""<section id="{'gidsen' if lang == 'nl' else 'guides'}" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{head[0]}</span><h2>{escape(head[1])}</h2><p class="lead">{escape(head[2])}</p></div>
    <div class="post-grid">{cards}</div>
    <p style="margin-top:24px"><strong>{head[3]}:</strong> {sp}</p>
    <p><strong>{head[4]}:</strong> {cl}</p>
    <p><a href="{gt['path']}">{head[5]} →</a></p>
  </div>
</section>
"""


def home(lang):
    t = T[lang]
    other = T[t["other"]]
    ids = {"nl": ("functies", "schermen"), "en": ("features", "screens")}[lang]
    subject = escape(t["notify_subject"]).replace(" ", "%20")
    soon = (f'<a class="soon" href="{PLAY_URL}&amp;hl={t["hl"]}" rel="noopener">{PLAY_SVG}'
            f'<span><small>{t["soon_small"]}</small><b>{t["soon"]}</b></span></a>')
    notify = f'<a class="btn btn-ghost" href="#{ids[0]}">{t["see_features"]}</a>'
    ld = {
        "@context": "https://schema.org", "@type": "MobileApplication", "name": t["name"],
        "alternateName": other["name"], "operatingSystem": "Android", "applicationCategory": "LifestyleApplication",
        "description": t["desc"], "url": DOMAIN + t["path"], "image": f"{DOMAIN}/assets/img/og-{lang}.jpg",
        "inLanguage": ["nl", "en"], "offers": [{"@type": "Offer", "name": "Free" if lang == "en" else "Gratis", "price": "0", "priceCurrency": "EUR"},
                   {"@type": "Offer", "name": t["pro_month"], "price": "2.99", "priceCurrency": "EUR",
                    "priceSpecification": {"@type": "UnitPriceSpecification", "price": "2.99", "priceCurrency": "EUR", "billingDuration": "P1M"}},
                   {"@type": "Offer", "name": t["pro_year"], "price": "19.99", "priceCurrency": "EUR",
                    "priceSpecification": {"@type": "UnitPriceSpecification", "price": "19.99", "priceCurrency": "EUR", "billingDuration": "P1Y"}}],
        "installUrl": PLAY_URL, "downloadUrl": PLAY_URL,
        "author": {"@type": "Organization", "name": "Grounded Studio", "url": "https://grounded-studio.app/"},
    }
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": t["name"], "url": DOMAIN + t["path"],
               "inLanguage": lang, "publisher": {"@type": "Organization", "name": "Grounded Studio", "url": "https://grounded-studio.app/"}}
    extra = (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(site_ld, ensure_ascii=False)}</script>\n'
             + crumbs(lang, [(t["name"], t["path"])])[1])
    if lang == "nl":
        # First visit with a non-Dutch browser: offer English once (no forced redirect).
        extra += ("<script>try{if(/\\/\\/wagbook\\.app/.test(document.referrer))localStorage.setItem('kb-lang','nl');if(!localStorage.getItem('kb-lang')&&!/^nl\\b/i.test(navigator.language||'')"
                  "&&!/bot|crawl|spider/i.test(navigator.userAgent)){localStorage.setItem('kb-lang','en');location.replace('/en/')}}catch(e){}</script>\n")

    reasons = "".join(
        f'<div class="card {tone}"><div class="ico" aria-hidden="true">{ico}</div><h3>{escape(title)}</h3><p>{escape(desc)}</p></div>'
        for ico, tone, title, desc in t["reasons"])
    video = ""
    if True:
        v = sys.modules["extra"].VIDEOS[lang]
        video = f"""
<section id="video" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{t['video_eyebrow']}</span><h2>{escape(t['video_title'])}</h2></div>
    <div class="video home-video" id="video-box">
      <button type="button" class="video-play" aria-label="{escape(v['play'])}">
        <img src="{v['thumb']}" alt="{escape(v['name'])}" width="1280" height="720" loading="lazy">
        <span class="video-btn" aria-hidden="true"></span>
      </button>
    </div>
    <p class="meta center">{escape(v['consent'])} <a href="{v['path']}">{t['video_more']}</a></p>
  </div>
</section>
<script>document.querySelector('#video-box .video-play').addEventListener('click',function(){{var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/{v['id']}?autoplay=1&rel=0';f.title={json.dumps(v['name'], ensure_ascii=False)};f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;var d=document.getElementById('video-box');d.innerHTML='';d.appendChild(f)}});</script>
"""
    reviews = ""
    if REVIEWS.get(lang):
        items = "".join(f'<figure class="card review"><blockquote>“{escape(q)}”</blockquote><figcaption>{escape(who)}</figcaption></figure>'
                        for q, who in REVIEWS[lang])
        reviews = f"""
<section id="reviews" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{t['reviews_eyebrow']}</span><h2>{escape(t['reviews_title'])}</h2></div>
    <div class="grid">{items}</div>
  </div>
</section>
"""
    feats = "".join(
        f'<div class="card {tone}"><div class="ico" aria-hidden="true">{ico}</div><h3>{escape(title)}'
        f'{" <span class=\"pro\">PRO</span>" if pro else ""}</h3><p>{escape(desc)}</p></div>'
        for ico, tone, title, desc, pro in t["features"])
    spots = ""
    for i, (img, eb, title, text, bullets) in enumerate(t["spots"][1:]):
        lis = "".join(f"<li>{escape(b)}</li>" for b in bullets)
        spots += (f'<div class="spot{" flip" if i % 2 else ""}"><div class="text"><span class="eyebrow">{escape(eb)}</span>'
                  f'<h2>{escape(title)}</h2><p class="lead" style="margin-top:14px">{escape(text)}</p><ul>{lis}</ul></div>'
                  f'{phone(f"{img}-{lang}", f"{t["name"]}: {title}")}</div>')
    shots = "".join(f'<figure>{phone(f"{img}-{lang}", f"{t["name"]}: {cap}")}<figcaption>{escape(cap)}</figcaption></figure>'
                    for img, cap in t["shots"])
    free = "".join(f"<li>{escape(x)}</li>" for x in t["free_items"])
    pro = "".join(f"<li>{escape(x)}</li>" for x in t["pro_items"])
    faq = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in t["faq"])
    trust = "".join(f'<li><span aria-hidden="true">{i}</span>{escape(x)}</li>' for i, x in t["trust"])
    badges = "".join(f"<span><i></i>{escape(b)}</span>" for b in t["badges"])
    kw = "".join(f'<figure class="kw-{m}"><img src="/assets/img/kwispel-{m}.svg" alt="{escape(t['kw_alt'])}: {escape(n.lower())}" width="150" height="150" loading="lazy">'
                 f'<figcaption><b>{escape(n)}</b><span>{escape(d)}</span></figcaption></figure>' for m, n, d in t["kw"])

    css = f'<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">'
    kwispel = '\n<link rel="stylesheet" href="/assets/kwispel.css?v=1">\n<script src="/assets/kwispel.js?v=1" defer></script>'  # Kwispel, alive: home page only
    return head(lang, t["title"], t["desc"], t["path"], other["path"], lang, extra).replace(css, css + kwispel) + header(lang, t["path"], other["path"]) + f"""<main id="main">
<section class="hero" style="padding-top:48px">
  <div class="wrap">
    <div>
      <img class="hero-icon" src="/assets/img/icon.webp" alt="{t['name']}" width="72" height="72">
      <h1 class="hero-h1">{t['h1']}</h1>
      <p class="slogan">{t['slogan']}</p>
      <p class="lead">{escape(t['lead'])}</p>
      <div class="actions">{soon}{notify}</div>
      <div class="badges">{badges}</div>
    </div>
    <div class="phones">
      {phone(f"today-{lang}", t['alt_today'], "main", eager=True)}
      {phone(f"pets-{lang}", t['alt_pets'], "back")}
    </div>
  </div>
</section>

<div class="trust"><div class="wrap"><ul>{trust}</ul></div></div>

<section id="{ids[0]}">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{t['feat_eyebrow']}</span><h2>{escape(t['feat_title'])}</h2><p class="lead">{escape(t['feat_lead'])}</p></div>
    <div class="grid">{reasons}</div>
    <a class="post-cta" href="{tag_page.TX[lang]['path']}" style="text-decoration:none;color:inherit;margin-top:28px"><img src="/assets/img/kwispel-happy.svg" alt="" width="96" height="96" loading="lazy"><div><span class="eyebrow">{'Nieuw' if lang == 'nl' else 'New'}</span><h2>{'Slimme penning: dier kwijt, snel weer thuis' if lang == 'nl' else 'Smart tag: pet lost, home again fast'}</h2><p>{'Wie je dier vindt, scant de penning en jij krijgt een melding met de plek op de kaart. Nu in de app, de kant-en-klare penning is binnenkort te bestellen in de webshop.' if lang == 'nl' else 'Whoever finds your pet scans the tag and you get an alert with the spot on the map. In the app now, the ready-made tag will soon be available in our web shop.'}</p><span class="btn btn-primary">{'Bekijk hoe het werkt' if lang == 'nl' else 'See how it works'} →</span></div></a>
    <details class="all-feats"><summary>{t['all_feats'].format(n=len(t['features']))}</summary><div class="grid">{feats}</div></details>
  </div>
</section>

<section id="pro" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{t['pro_eyebrow']}</span><h2>{escape(t['pro_title'])}</h2><p class="lead">{escape(t['pro_lead'])}</p></div>
    <div class="plans">
      <div class="plan"><h3>{t['free_title']}</h3><p class="price">{escape(t['free_price'])}</p><ul>{free}</ul></div>
      <div class="plan pro-plan"><h3>{t['name']} {t['pro_title2']}</h3><p class="price">{escape(t['pro_price'])}</p><ul>{pro}</ul></div>
    </div>
    <div class="actions" style="margin-top:26px">{soon}</div>
  </div>
</section>
{video}
<section style="padding-top:20px">
  <div class="wrap">{spots}</div>
</section>

<section class="kw-band" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{t['kw_eyebrow']}</span><h2>{escape(t['kw_title'])}</h2><p class="lead">{escape(t['kw_lead'])}</p></div>
    <div class="kw">{kw}</div>
  </div>
</section>

<section id="{ids[1]}" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{t['shots_eyebrow']}</span><h2>{escape(t['shots_title'])}</h2><p class="lead">{escape(t['shots_lead'])}</p></div>
    <div class="shots" tabindex="0" aria-label="{escape(t['shots_title'])}">{shots}</div>
  </div>
</section>

{reviews}
{home_guides(lang)}<section id="faq" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{t['faq_eyebrow']}</span><h2>{escape(t['faq_title'])}</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>

<section style="padding-top:20px;padding-bottom:40px">
  <div class="wrap">
    <div class="cta">
      <img class="cta-kw" src="/assets/img/kwispel-party.svg" alt="{escape(t['kw_alt'])}" width="130" height="130" loading="lazy">
      <h2>{escape(t['cta_title'])}</h2>
      <p>{escape(t['cta_text'])}</p>
      <div class="actions">{soon}<a class="btn btn-primary" href="mailto:{MAIL}?subject={subject}">{MAIL_SVG}{t['notify']}</a></div>
    </div>
  </div>
</section>
</main>
""" + footer(lang)


def privacy(lang):
    p = PRIVACY[lang]
    t = T[lang]
    other = T[t["other"]]
    body = "".join(f"<h2{(' id=\"' + sec[2] + '\"') if len(sec) > 2 else ''}>{escape(sec[0])}</h2>" + "".join(f"<p>{x}</p>" for x in sec[1]) for sec in p["sections"])
    c_html, c_ld = crumbs(lang, [(t["name"], t["path"]), (p["h1"], t["privacy"])])
    return head(lang, p["title"], p["desc"], t["privacy"], other["privacy"], lang, c_ld) + header(lang, t["privacy"], other["privacy"], nav=False) + f"""<main id="main" class="legal">
{c_html}
<h1 style="margin-top:18px">{p['h1']}</h1>
<p class="meta">{p['meta']}</p>
<p class="summary">{p['summary']}</p>
{body}
</main>
""" + footer(lang)


def render_body(blocks):
    out = []
    for kind, val in blocks:
        if kind == "h2":
            out.append(f"<h2>{escape(val)}</h2>")
        elif kind == "p":
            out.append(f"<p>{val}</p>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in val) + "</ul>")
        elif kind == "tip":
            out.append(f'<aside class="tip"><span aria-hidden="true">💡</span><p>{val}</p></aside>')
    return "\n".join(out)


def seasons_html(lang):
    """The seasonal series: four columns with the articles of each season."""
    b = BLOG_T[lang]
    cols = []
    for key, label in b["seasons"].items():
        items = "".join(f'<li><a href="{b['path']}{a[lang]['slug']}/">{escape(a[lang]['title'])}</a></li>'
                        for a in ARTICLES if a.get("season") == key)
        cols.append(f'<div class="season"><h3>{label}</h3><ul>{items}</ul></div>')
    return f'<h2 class="also">{escape(b["seasons_title"])}</h2><div class="seasons">{"".join(cols)}</div>'


def blog_index(lang):
    t, b = T[lang], BLOG_T[lang]
    other = T[t["other"]]
    ob = BLOG_T[t["other"]]
    c_html, c_ld = crumbs(lang, [(t["name"], t["path"]), (b["h1"], b["path"])])
    items = [{"@type": "ListItem", "position": i + 1, "url": f'{DOMAIN}{b["path"]}{a[lang]["slug"]}/', "name": a[lang]["title"]}
             for i, a in enumerate(ARTICLES)]
    list_ld = {"@context": "https://schema.org", "@type": "Blog", "name": f'{t["name"]} {b["h1"]}', "url": DOMAIN + b["path"],
               "inLanguage": lang, "publisher": {"@type": "Organization", "name": "Grounded Studio"},
               "blogPost": [{"@type": "BlogPosting", "headline": a[lang]["title"], "url": f'{DOMAIN}{b["path"]}{a[lang]["slug"]}/',
                             "datePublished": art_date(a)} for a in ARTICLES]}
    extra = c_ld + f'<script type="application/ld+json">{json.dumps(list_ld, ensure_ascii=False)}</script>\n'
    del items
    cards = "".join(
        f'<a class="post-card" href="{b["path"]}{a[lang]["slug"]}/"><span class="post-ico" aria-hidden="true">{a["emoji"]}</span>'
        f'<h2>{escape(a[lang]["title"])}</h2><p>{escape(a[lang]["desc"])}</p>'
        f'<span class="post-meta">{b["read"].format(n=a[lang]["read"])} · {b["more"]} →</span></a>' for a in ARTICLES)
    also = ""
    if b["also_links"]:
        also = (f'<h2 class="also">{escape(b["also"])}</h2><ul class="also-list">'
                + "".join(f'<li><a href="{u}">{escape(n)}</a></li>' for u, n in b["also_links"]) + "</ul>")
    return head(lang, b["title"], b["desc"], b["path"], ob["path"], lang, extra) + header(lang, b["path"], ob["path"], nav=False) + f"""<main id="main" class="blog">
<div class="wrap">
{c_html}
<h1>{b['h1']}</h1>
<p class="lead" style="margin-top:12px">{escape(b['lead'])}</p>
{seasons_html(lang)}
<div class="post-grid">{cards}</div>
{also}
</div>
</main>
""" + footer(lang)


def article(lang, a):
    t, b = T[lang], BLOG_T[lang]
    o = t["other"]
    ob = BLOG_T[o]
    art = a[lang]
    path = f'{b["path"]}{art["slug"]}/'
    other_path = f'{ob["path"]}{a[o]["slug"]}/'
    c_html, c_ld = crumbs(lang, [(t["name"], t["path"]), (b["h1"], b["path"]), (art["title"], path)])
    art_ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": art["title"], "description": art["desc"],
              "inLanguage": lang, "datePublished": art_date(a), "dateModified": art_date(a),
              "mainEntityOfPage": DOMAIN + path, "url": DOMAIN + path, "image": f"{DOMAIN}/assets/img/og-{lang}.jpg",
              "author": {"@type": "Organization", "name": "Grounded Studio", "url": "https://grounded-studio.app/"},
              "publisher": {"@type": "Organization", "name": "Grounded Studio", "url": "https://grounded-studio.app/",
                            "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/icon-512.png"}},
              "about": {"@type": "MobileApplication", "name": t["name"], "url": DOMAIN + t["path"]}}
    extra = (c_ld + f'<script type="application/ld+json">{json.dumps(art_ld, ensure_ascii=False)}</script>\n'
             + '<meta property="article:published_time" content="' + art_date(a) + '">\n')
    related = "".join(f'<li><a href="{b["path"]}{x[lang]["slug"]}/">{x["emoji"]} {escape(x[lang]["title"])}</a></li>'
                      for x in ARTICLES if x is not a)
    title = f'{art.get("seo", art["title"])} | {t["name"]}'
    return head(lang, title, art["desc"], path, other_path, lang, extra).replace(
        '<meta property="og:type" content="website">', '<meta property="og:type" content="article">') + header(lang, path, other_path, nav=False) + f"""<main id="main" class="legal article">
{c_html}
<p class="post-emoji" aria-hidden="true">{a['emoji']}</p>
<h1>{escape(art['title'])}</h1>
<p class="meta">{b['published']} <time datetime="{art_date(a)}">{nice_date(art_date(a), lang)}</time> · {b['read'].format(n=art['read'])} · <a href="{other_path}" hreflang="{o}" lang="{o}">{b['other_lang']}</a></p>
<p class="summary">{escape(art['desc'])}</p>
{render_body(art['body'])}
<div class="post-cta">
  <img src="/assets/img/kwispel-happy.svg" alt="{escape(t['kw_alt'])}" width="96" height="96" loading="lazy">
  <div><h2>{escape(b['cta_title'])}</h2><p>{escape(b['cta_text'])}</p>
  <a class="btn btn-primary" href="{PLAY_URL}&amp;hl={t['hl']}" rel="noopener">{escape(b['cta_btn'])}</a></div>
</div>
<h2>{escape(b['related'])}</h2>
<ul class="related">{related}</ul>
</main>
""" + footer(lang)


def llms_txt():
    lines = ["# Kwispelboek (Wagbook)", "",
             "> Kwispelboek (Dutch) / Wagbook (English) is an Android app by Grounded Studio (the Netherlands) to keep track of "
             "pet health: vaccinations, deworming, flea & tick treatments, medication courses, vet visits and costs, weight, "
             "travel checklists, a missing-pet poster, a diary, monthly photo album, year in review, first aid, 'on this day' memories, seasonal tips (fireworks, ticks, heat) and a memorial page for pets that passed away, with reminders. "
             "Also: appointments (vet, groomer, kennel) with calendar export, a vet room screen with your questions, costs per month, milestones, a sitter mode, "
             "a daily routine (food, walks, litter box) with reminders at set times that household members tick off together (also from the notification), "
             "a medicine and flea-treatment supply count, a growth film from monthly photos (saving is PRO) and a one-tap starter care plan for the first pet. No account needed: data lives on the phone; only optional household sharing (end-to-end encrypted) and AI scans go through a server. "
             "Free for up to 2 pets; PRO (€2.99/month or €19.99/year) adds unlimited pets, PDF overviews, insurance claims and AI scanning (passport, vaccine sticker, invoice, medicine label). "
             "Available on Google Play: " + PLAY_URL + "", "",
             "## Main pages",
             f"- [Kwispelboek (Dutch)]({DOMAIN}/): features, screenshots, pricing and FAQ",
             f"- [Wagbook (English)]({DOMAIN}/en/): features, screenshots, pricing and FAQ",
             f"- [Privacy policy (Dutch)]({DOMAIN}/privacy/)",
             f"- [Privacy policy (English)]({DOMAIN}/en/privacy/)", "",
             "## Blog (Dutch)"]
    lines += [f'- [{a["nl"]["title"]}]({DOMAIN}/blog/{a["nl"]["slug"]}/): {a["nl"]["desc"]}' for a in ARTICLES]
    lines += ["", "## Blog (English)"]
    lines += [f'- [{a["en"]["title"]}]({DOMAIN}/en/blog/{a["en"]["slug"]}/): {a["en"]["desc"]}' for a in ARTICLES]
    lines += ["", "## Tools, species pages and checklists (Dutch)"] + extra.llms_lines("nl", DOMAIN)
    lines += ["", "## Guides (Dutch)"] + guides.llms_lines("nl", DOMAIN)
    lines += ["", "## Video (Dutch)", f"- [{extra.VIDEO['h1']}]({DOMAIN}{extra.VIDEO['path']}): {extra.VIDEO['desc']}"]
    lines += ["", "## Tools, species pages and checklists (English)"] + extra.llms_lines("en", EN_DOMAIN)
    lines += ["", "## Guides (English)"] + guides.llms_lines("en", EN_DOMAIN)
    lines += ["", "## Optional",
              "- [Grounded Studio](https://grounded-studio.app/): the studio behind the app",
              "- Contact: contact@grounded-studio.app", ""]
    return "\n".join(lines)


NOT_FOUND = f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pagina niet gevonden – Kwispelboek</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "fd857a6afd0c4ecdbaa74eafc299b943"}}'></script><!-- End Cloudflare Web Analytics -->
</head>
<body>
<main class="legal" style="text-align:center;padding-top:96px">
<img src="/assets/img/kwispel-curious.svg" alt="Kwispel, de mascotte van Kwispelboek" width="140" height="140" style="margin:0 auto 16px">
<h1>Oeps, deze pagina is weggelopen</h1>
<p class="meta">This page ran off. Let’s go back home.</p>
<div class="actions" style="justify-content:center;margin-top:24px">
<a class="btn btn-primary" href="/">Naar Kwispelboek</a><a class="btn btn-ghost" href="/en/">English</a>
</div>
</main>
</body>
</html>
"""

MANIFEST = {
    "name": "Kwispelboek", "short_name": "Kwispelboek", "start_url": "/", "display": "browser",
    "background_color": "#F2F6F9", "theme_color": "#2B7A9E",
    "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}],
}

SITEMAP_URLS = [("/", "/en/", site_lastmod()), ("/privacy/", "/en/privacy/", BLOG_DATE), ("/blog/", "/en/blog/", site_lastmod())] + [
    (f"/blog/{a['nl']['slug']}/", f"/en/blog/{a['en']['slug']}/", art_date(a)) for a in ARTICLES] + guides.pages() + extra.pages() + tag_page.pages()


def page_lastmod(root, rel, fallback):
    """lastmod for the sitemap: today when the freshly built page differs from
    the committed one (or is new), otherwise the date of its last commit."""
    import datetime
    import subprocess
    crlf, lf = bytes([13, 10]), bytes([10])
    try:
        now = (root / rel).read_bytes().replace(crlf, lf)
        old = subprocess.run(["git", "-C", str(root), "show", f"HEAD:{rel}"], capture_output=True)
        if old.returncode != 0 or old.stdout.replace(crlf, lf) != now:
            return datetime.date.today().isoformat()
        last = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%cs", "--", rel],
                              capture_output=True, text=True).stdout.strip()
        return last or fallback
    except OSError:
        return fallback


def sitemap(lang):
    rows = []
    for nl, en, mod in SITEMAP_URLS:
        nl_url, en_url = DOMAIN + nl, EN_DOMAIN + en[3:]
        root, rel = (SITE, nl.lstrip("/")) if lang == "nl" else (EN_SITE, en[4:])
        mod = page_lastmod(root, rel + "index.html", mod)
        rows.append(f"""  <url>
    <loc>{nl_url if lang == "nl" else en_url}</loc>
    <lastmod>{mod}</lastmod>
    <xhtml:link rel="alternate" hreflang="nl" href="{nl_url}"/>
    <xhtml:link rel="alternate" hreflang="en" href="{en_url}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{en_url}"/>
  </url>""")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml"'
            ' xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
            + "\n".join(rows + [extra.video_sitemap_row(sys.modules[__name__], lang)]) + "\n</urlset>\n")


STATIC = ("/assets/", "/favicon", "/icon-", "/apple-touch-icon", "/site.webmanifest")


def nl_links(text):
    """Links from the Dutch site to English pages go to wagbook.app."""
    text = text.replace(DOMAIN + "/en/", EN_DOMAIN + "/")
    text = text.replace('href="/en/', f'href="{EN_DOMAIN}/')
    return text.replace("location.replace('/en/')", f"location.replace('{EN_DOMAIN}/')")


def en_links(text):
    """An English page as served from wagbook.app: /en/... becomes /..., Dutch pages become absolute links."""
    def fix(m):
        attr, path = m.group(1), m.group(2)
        if path.startswith("/en/"):
            return f'{attr}="{path[3:]}"'
        if path.startswith(STATIC):
            return m.group(0)
        return f'{attr}="{DOMAIN}{path}"'
    text = re.sub(r'(href|src)="(/[^"]*)"', fix, text)
    text = text.replace(DOMAIN + "/en/", EN_DOMAIN + "/")
    for s in ("/assets/", "/icon-512.png"):
        text = text.replace(DOMAIN + s, EN_DOMAIN + s)
    return text


def redirect_stub(target):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Wagbook</title>
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}"+location.hash)</script>
</head>
<body><a href="{target}">{target}</a></body>
</html>
"""


def out(f, text):
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8", newline="\n")


def write(rel, text):
    out(SITE / rel, nl_links(text))


def write_en(rel, text):
    """rel without the en/ prefix, e.g. "privacy/index.html"."""
    out(EN_SITE / rel, en_links(text))
    out(SITE / "en" / rel, redirect_stub(EN_DOMAIN + "/" + rel.removesuffix("index.html")))


NOT_FOUND_EN = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found – Wagbook</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "fd857a6afd0c4ecdbaa74eafc299b943"}}'></script><!-- End Cloudflare Web Analytics -->
</head>
<body>
<main class="legal" style="text-align:center;padding-top:96px">
<img src="/assets/img/kwispel-curious.svg" alt="Kwispel, the Wagbook mascot" width="140" height="140" style="margin:0 auto 16px">
<h1>Oops, this page ran off</h1>
<p class="meta">Let’s go back home.</p>
<div class="actions" style="justify-content:center;margin-top:24px">
<a class="btn btn-primary" href="/">Go to Wagbook</a><a class="btn btn-ghost" href="{DOMAIN}/">Nederlands</a>
</div>
</main>
</body>
</html>
"""

# Old English pages and their redirects are rebuilt from scratch.
shutil.rmtree(SITE / "en", ignore_errors=True)
for d in ("assets", "blog", "privacy", "tools", "for", "checklists", "_print"):
    shutil.rmtree(EN_SITE / d, ignore_errors=True)
shutil.copytree(SITE / "assets", EN_SITE / "assets")
for f in ("favicon.ico", "favicon-32.png", "apple-touch-icon.png", "icon-192.png", "icon-512.png"):
    shutil.copy2(SITE / f, EN_SITE / f)

write("index.html", home("nl"))
write_en("index.html", home("en"))
write("privacy/index.html", privacy("nl"))
write_en("privacy/index.html", privacy("en"))
write("blog/index.html", blog_index("nl"))
write_en("blog/index.html", blog_index("en"))
for a in ARTICLES:
    write(f"blog/{a['nl']['slug']}/index.html", article("nl", a))
    write_en(f"blog/{a['en']['slug']}/index.html", article("en", a))
extra.build(sys.modules[__name__])
tag_page.build(sys.modules[__name__])
guides.build(sys.modules[__name__], extra)
write("llms.txt", llms_txt())
out(EN_SITE / "llms.txt", nl_links(llms_txt()))
write("404.html", NOT_FOUND)
out(EN_SITE / "404.html", NOT_FOUND_EN)
write("site.webmanifest", json.dumps(MANIFEST, indent=2))
out(EN_SITE / "site.webmanifest", json.dumps({**MANIFEST, "name": "Wagbook", "short_name": "Wagbook"}, indent=2))
# Cross-promo block for the other Grounded Studio apps (re-added after every
# build). Before the sitemap: page_lastmod compares the finished pages with
# the committed ones, so without the block every page looked changed.
import subprocess as _sp, sys as _sys, os as _os  # noqa: E402
_XP = r"C:\meten_weten_bouw\scripts\cross_promo.py"
if _os.path.exists(_XP):
    _sp.run([_sys.executable, "-I", _XP, "kwispelboek", "wagbook"], check=False)

write("sitemap.xml", sitemap("nl"))
out(EN_SITE / "sitemap.xml", sitemap("en"))
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
out(EN_SITE / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {EN_DOMAIN}/sitemap.xml\n")
write("CNAME", "kwispelboek.app\n")
out(EN_SITE / "CNAME", "wagbook.app\n")
import pdfs  # noqa: E402
pdfs.make(SITE, EN_SITE, extra)
print("built")
