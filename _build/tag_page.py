"""The smart tag page ("slimme penning"): /penning/ on kwispelboek.app and
/smart-tag/ on wagbook.app. The feature is in the app (1.4.8); ready-made
NFC tags are not for sale yet, so the page says "coming soon" for those."""
import json
from html import escape

DATE = "2026-12-20"

TX = {
    "nl": {
        "path": "/penning/", "crumb": "Slimme penning", "menu": "Slimme penning",
        "title": "Slimme penning met QR en NFC: hond kwijt, snel terug | Kwispelboek",
        "desc": "Wie je hond of kat vindt, scant de penning en ziet je foto en nummer. Deelt de vinder de locatie, dan krijg jij een melding met de plek op de kaart.",
        "eyebrow": "Nieuw in Kwispelboek 1.4.8",
        "h1": "Slimme penning voor je hond of kat",
        "slogan": 'Dier kwijt?<br><span class="accent">Zo is het snel weer thuis</span>',
        "lead": "Wie je dier vindt, scant de penning met een gewone telefooncamera of houdt de telefoon ertegen. Er opent een pagina met de foto van je dier en hoe je bereikbaar bent. Deelt de vinder de locatie, dan krijg jij een melding met de plek op de kaart.",
        "btn_app": "Nu gratis in de app", "btn_buy": "Penning bestellen: binnenkort",
        "badges": ["Geen app nodig voor de vinder", "QR en NFC", "Geen abonnement"],
        "alt_finder": "De pagina die de vinder ziet: foto van Bommel, een knop om de locatie te delen en een knop om te bellen",
        "alt_tag": "Kwispelboek: de slimme penning van Bommel met QR-code, NFC en de notitie voor de vinder",
        "alt_alert": "Melding op het vergrendelscherm: Bommel is gevonden! Tik om te zien waar",
        "how_eb": "Zo werkt het", "how_h": "Van gevonden naar weer thuis in drie stappen",
        "how": [
            ("📱", "", "1. De vinder scant of tikt", "Met de camera van elke telefoon, of door de telefoon tegen de NFC-chip te houden. De vinder hoeft niets te installeren."),
            ("🐶", "amber", "2. De vinder ziet wie het is", "Een vriendelijke pagina met de foto en naam van je dier, jouw notitie (zoals ‘Ik ben bang voor fietsen’) en als je dat wilt een belknop."),
            ("📍", "sage", "3. Jij krijgt een melding", "Drukt de vinder op ‘Laat mijn baasje weten waar ik ben’, dan krijg je de plek op de kaart, met een bericht en nummer als de vinder die achterlaat."),
        ],
        "spots": [
            ("finder", "Wat de vinder ziet", "Een pagina die meteen duidelijk is",
             "Geen app, geen account: de vinder ziet direct wie je dier is en wat te doen. De pagina is in het Nederlands of Engels, afhankelijk van de telefoon van de vinder.",
             ["Foto, naam en jouw notitie", "Eén knop om de locatie te delen", "Bellen kan als jij je nummer toont"]),
            ("alert", "Jouw melding", "Je ziet waar je dier is gevonden",
             "Deelt de vinder de locatie, dan krijg je een melding. Tik erop en je ziet de plek, hoe nauwkeurig die is en het bericht van de vinder. Met één tik open je de route in Kaarten of bel je de vinder.",
             ["Plek op de kaart met nauwkeurigheid", "Bericht en nummer van de vinder", "‘Open in Kaarten’ en ‘Bel vinder’"]),
            ("tag", "In de app", "Alles regel je zelf in Kwispelboek",
             "Maak de code voor je dier, print hem als sticker of zet hem op een NFC-chip. Pas de notitie aan, kies of je nummer zichtbaar is en zie alle meldingen terug.",
             ["Printen, delen of op een NFC-chip zetten", "Notitie voor de vinder en je nummer aan of uit", "Vermist? De pagina wordt rood (PRO)"]),
        ],
        "buy_eb": "Penning", "buy_h": "Nu al te gebruiken, de kant-en-klare penning komt in de webshop",
        "plans": [
            ("Gratis", "Nu in de app", ["Eén slimme code voor je dier", "Print hem als sticker of zet hem op je eigen NFC-chip", "Meldingen als de vinder de locatie deelt"], "", ""),
            ("PRO", "Nu in de app", ["Een slimme code voor al je dieren", "Vermist-modus: de pagina wordt rood en vraagt vinders dringend om hulp", "Plus alles van Kwispelboek PRO"], "", ""),
            ("Kwispelboek-penning", "Binnenkort in de webshop", ["Stevige penning met QR-code én NFC-chip", "Koppelen in de app: houd hem tegen je telefoon of typ de code", "Meldingen altijd gratis, ook zonder PRO"], "soon", "Laat het me weten"),
        ],
        "notify_subject": "Laat het me weten als de Kwispelboek-penning te koop is",
        "honest_h": "Goed om te weten",
        "honest": "De slimme penning is geen GPS-tracker. Hij zendt zelf niets uit en heeft geen batterij. Je krijgt pas een plek als iemand je dier vindt en de penning scant. Wel zo prettig: nooit opladen en niemand die je dier volgt.",
        "faq_h": "Vragen over de slimme penning",
        "faq": [
            ("Heeft de vinder een app nodig?", "Nee. Elke telefooncamera kan de QR-code scannen, en de meeste telefoons lezen de NFC-chip als je ze ertegen houdt. Er opent gewoon een webpagina."),
            ("Is het een GPS-tracker?", "Nee. De penning heeft geen batterij en zendt niets uit. Je ziet alleen een plek als een vinder de penning scant en zelf op de knop drukt om de locatie te delen."),
            ("Hoe snel krijg ik de melding?", "De app kijkt op de achtergrond ongeveer elk kwartier of er iets nieuws is; Android bepaalt precies wanneer. Open je Kwispelboek, dan zie je nieuwe meldingen meteen."),
            ("Wat gebeurt er met de locatie van de vinder?", "Die wordt alleen opgeslagen als de vinder zelf op de knop drukt, en na 30 dagen automatisch gewist. Alleen jij ziet hem in de app."),
            ("Wat staat er online?", "Alleen wat op de vinderspagina hoort: de naam, soort en foto van je dier, je notitie, je voornaam en, als je dat aanzet, je telefoonnummer. Koppel je de penning los, dan wissen we dat meteen."),
            ("Kan ik nu al een penning bestellen?", "Nog niet: de kant-en-klare Kwispelboek-penning met QR en NFC is binnenkort te bestellen in onze webshop. Je kunt nu al gratis een code maken in de app en die als sticker printen of op een eigen NFC-chip zetten."),
            ("Wat als mijn dier vermist is?", "Zet in de app ‘vermist’ aan (PRO). De pagina wordt dan rood en vraagt vinders dringend om hulp. Maak er ook meteen een vermist-poster bij, die is gratis."),
            ("Werkt het ook in het buitenland?", "Ja. De pagina werkt overal met internet, en is in het Nederlands of Engels, afhankelijk van de telefoon van de vinder."),
        ],
        "cta_h": "Maak nu de slimme code voor je dier", "cta_p": "Gratis in Kwispelboek. Print hem op een sticker of zet hem op een NFC-chip.",
        "cta_btn": "Gratis in Google Play",
    },
    "en": {
        "path": "/en/smart-tag/", "crumb": "Smart tag", "menu": "Smart tag",
        "title": "Smart pet tag with QR and NFC: lost dog, found fast | Wagbook",
        "desc": "Whoever finds your dog or cat scans the tag and sees your pet's photo and how to reach you. Share a location and you get an alert with the spot on the map.",
        "eyebrow": "New in Wagbook 1.4.8",
        "h1": "Smart tag for your dog or cat",
        "slogan": 'Pet lost?<br><span class="accent">Bring them home fast</span>',
        "lead": "Whoever finds your pet scans the tag with any phone camera or holds their phone to it. A page opens with your pet's photo and how to reach you. If the finder shares their location, you get an alert with the spot on the map.",
        "btn_app": "Free in the app now", "btn_buy": "Order a tag: coming soon",
        "badges": ["No app needed for the finder", "QR and NFC", "No subscription"],
        "alt_finder": "The page the finder sees: Bommel's photo, a button to share the location and a button to call",
        "alt_tag": "Wagbook: Bommel's smart tag with QR code, NFC and the note for the finder",
        "alt_alert": "Lock screen alert: Bommel was found! Tap to see where",
        "how_eb": "How it works", "how_h": "From found to home again in three steps",
        "how": [
            ("📱", "", "1. The finder scans or taps", "With any phone camera, or by holding the phone to the NFC chip. The finder doesn't need to install anything."),
            ("🐶", "amber", "2. The finder sees who it is", "A friendly page with your pet's photo and name, your note (like ‘I'm scared of bikes’) and, if you want, a call button."),
            ("📍", "sage", "3. You get an alert", "When the finder taps ‘Let my owner know where I am’, you get the spot on the map, with a message and number if the finder leaves them."),
        ],
        "spots": [
            ("finder", "What the finder sees", "A page that's clear right away",
             "No app, no account: the finder instantly sees who your pet is and what to do. The page is in English or Dutch, depending on the finder's phone.",
             ["Photo, name and your note", "One button to share the location", "Calling works if you show your number"]),
            ("alert", "Your alert", "See where your pet was found",
             "When the finder shares the location, you get an alert. Tap it to see the spot, how accurate it is and the finder's message. One tap opens the route in Maps or calls the finder.",
             ["Spot on the map with accuracy", "Message and number from the finder", "‘Open in Maps’ and ‘Call finder’"]),
            ("tag", "In the app", "You set it all up in Wagbook",
             "Make the code for your pet, print it as a sticker or put it on an NFC chip. Edit the note, choose whether your number is visible and see every alert.",
             ["Print, share or write it to an NFC chip", "Note for the finder and your number on or off", "Missing? The page turns red (PRO)"]),
        ],
        "buy_eb": "Tag", "buy_h": "Use it today, the ready-made tag is coming to our web shop",
        "plans": [
            ("Free", "In the app now", ["One smart code for your pet", "Print it as a sticker or write it to your own NFC chip", "Alerts when the finder shares the location"], "", ""),
            ("PRO", "In the app now", ["A smart code for all your pets", "Missing mode: the page turns red and urgently asks finders for help", "Plus everything in Wagbook PRO"], "", ""),
            ("Wagbook tag", "Soon in our web shop", ["Sturdy tag with a QR code and an NFC chip", "Link it in the app: hold it to your phone or type the code", "Alerts always free, even without PRO"], "soon", "Let me know"),
        ],
        "notify_subject": "Let me know when the Wagbook tag is for sale",
        "honest_h": "Good to know",
        "honest": "The smart tag is not a GPS tracker. It doesn't transmit anything and has no battery. You only get a location when someone finds your pet and scans the tag. The upside: no charging, and nobody tracking your pet.",
        "faq_h": "Questions about the smart tag",
        "faq": [
            ("Does the finder need an app?", "No. Any phone camera can scan the QR code, and most phones read the NFC chip when you hold them to it. It simply opens a web page."),
            ("Is it a GPS tracker?", "No. The tag has no battery and transmits nothing. You only see a location when a finder scans the tag and taps the button to share it."),
            ("How fast do I get the alert?", "The app checks in the background about every fifteen minutes; Android decides exactly when. Open Wagbook and you see new alerts right away."),
            ("What happens to the finder's location?", "It's only stored when the finder taps the button, and deleted automatically after 30 days. Only you see it in the app."),
            ("What is online?", "Only what belongs on the finder page: your pet's name, species and photo, your note, your first name and, if you turn it on, your phone number. Unlink the tag and we delete it right away."),
            ("Can I order a tag now?", "Not yet: the ready-made Wagbook tag with QR and NFC will soon be available to order in our web shop. You can already make a code for free in the app and print it as a sticker or write it to your own NFC chip."),
            ("What if my pet is missing?", "Turn on ‘missing’ in the app (PRO). The page turns red and urgently asks finders for help. Make a missing poster too, that one's free."),
            ("Does it work abroad?", "Yes. The page works anywhere with internet, in English or Dutch depending on the finder's phone."),
        ],
        "cta_h": "Make the smart code for your pet now", "cta_p": "Free in Wagbook. Print it on a sticker or write it to an NFC chip.",
        "cta_btn": "Free on Google Play",
    },
}


def other(lang):
    return "en" if lang == "nl" else "nl"


def pages():
    return [(TX["nl"]["path"], TX["en"]["path"], DATE)]


def page(b, lang):
    t = TX[lang]
    o = TX[other(lang)]
    T = b.T[lang]
    play = f'{b.PLAY_URL}&amp;hl={T["hl"]}'
    mail = f'mailto:{b.MAIL}?subject={escape(t["notify_subject"]).replace(" ", "%20")}'
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    trail = [(T["name"], T["path"]), (t["crumb"], t["path"])]
    c_html, c_ld = b.crumbs(lang, trail)
    extra = f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n' + c_ld

    badges = "".join(f"<span><i></i>{escape(x)}</span>" for x in t["badges"])
    how = "".join(f'<div class="card {tone}"><div class="ico" aria-hidden="true">{ico}</div><h3>{escape(h)}</h3><p>{escape(p)}</p></div>'
                  for ico, tone, h, p in t["how"])
    spots = ""
    for i, (img, eb, h, p, bullets) in enumerate(t["spots"]):
        lis = "".join(f"<li>{escape(x)}</li>" for x in bullets)
        alt = t[f"alt_{img}"]
        spots += (f'<div class="spot{" flip" if i % 2 else ""}"><div class="text"><span class="eyebrow">{escape(eb)}</span>'
                  f'<h2>{escape(h)}</h2><p class="lead" style="margin-top:14px">{escape(p)}</p><ul>{lis}</ul></div>'
                  f'{b.phone(f"{img}-{lang}", alt)}</div>')
    plans = ""
    for name, when, items, cls, btn in t["plans"]:
        lis = "".join(f"<li>{escape(x)}</li>" for x in items)
        tag = f'<span class="eyebrow" style="background:#FFE3A6;color:#7A4B00">{escape(when)}</span>' if cls else f'<span class="eyebrow">{escape(when)}</span>'
        action = (f'<a class="btn btn-ghost" href="{mail}">{escape(btn)}</a>' if cls
                  else f'<a class="btn btn-primary" href="{play}" rel="noopener">{escape(t["btn_app"])}</a>')
        plans += (f'<div class="card"{" style=\"outline:3px dashed var(--sunny);outline-offset:-3px\"" if cls else ""}>{tag}<h3>{escape(name)}</h3>'
                  f'<ul class="ticks">{lis}</ul><div class="actions" style="margin-top:18px">{action}</div></div>')
    faq = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in t["faq"])

    style = ("<style>.ticks{list-style:none;padding:0;margin:14px 0 0;display:grid;gap:10px}"
             ".ticks li{display:flex;gap:10px;color:var(--muted);font-weight:600}"
             ".ticks li::before{content:'✓';color:var(--sage);font-weight:900}"
             ".honest{background:var(--sunny-soft);border-radius:var(--radius);padding:22px 26px;max-width:800px;margin:0 auto}"
             ".honest h2{font-size:1.2rem;margin:0 0 6px}</style>\n")

    return (b.head(lang, t["title"], t["desc"], t["path"], o["path"], lang, extra + style)
            + b.header(lang, t["path"], o["path"], nav=False) + f"""<main id="main">
<div class="wrap" style="padding-top:24px">{c_html}</div>
<section class="hero" style="padding-top:24px">
  <div class="wrap">
    <div>
      <span class="eyebrow">{escape(t['eyebrow'])}</span>
      <h1 class="hero-h1">{escape(t['h1'])}</h1>
      <p class="slogan">{t['slogan']}</p>
      <p class="lead">{escape(t['lead'])}</p>
      <div class="actions"><a class="btn btn-primary" href="{play}" rel="noopener">{escape(t['btn_app'])}</a><a class="btn btn-ghost" href="#{'kopen' if lang == 'nl' else 'buy'}">{escape(t['btn_buy'])}</a></div>
      <div class="badges">{badges}</div>
    </div>
    <div class="phones">
      {b.phone(f"finder-{lang}", t['alt_finder'], "main", eager=True)}
      {b.phone(f"tag-{lang}", t['alt_tag'], "back")}
    </div>
  </div>
</section>

<section style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{escape(t['how_eb'])}</span><h2>{escape(t['how_h'])}</h2></div>
    <div class="grid">{how}</div>
  </div>
</section>

<section style="padding-top:20px">
  <div class="wrap">{spots}</div>
</section>

<section id="{'kopen' if lang == 'nl' else 'buy'}" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><span class="eyebrow">{escape(t['buy_eb'])}</span><h2>{escape(t['buy_h'])}</h2></div>
    <div class="grid">{plans}</div>
  </div>
</section>

<section style="padding-top:20px;padding-bottom:20px">
  <div class="wrap"><div class="honest"><h2>{escape(t['honest_h'])}</h2><p>{escape(t['honest'])}</p></div></div>
</section>

<section id="faq" style="padding-top:40px">
  <div class="wrap">
    <div class="head"><h2>{escape(t['faq_h'])}</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>

<section style="padding-top:20px">
  <div class="wrap">
    <div class="cta">
      <img class="cta-kw" src="/assets/img/kwispel-happy.svg" alt="{escape(T['kw_alt'])}" width="130" height="130" loading="lazy">
      <h2>{escape(t['cta_h'])}</h2>
      <p>{escape(t['cta_p'])}</p>
      <div class="actions"><a class="soon" href="{play}" rel="noopener">{b.PLAY_SVG}<span><small>{T['soon_small']}</small><b>{T['soon']}</b></span></a></div>
    </div>
  </div>
</section>
</main>
""" + b.footer(lang))


def build(b):
    b.write("penning/index.html", page(b, "nl"))
    b.write_en("smart-tag/index.html", page(b, "en"))
