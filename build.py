#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les pages du site AUDIOGEN : accueil + une page par plugin."""

import json, os, pathlib

RACINE = pathlib.Path(__file__).parent
MARQUE = "#ff5f57"
SITE = "https://audiogen-plugin.github.io"
KOFI = "https://ko-fi.com/audiogenplugin"
MAIL = "audiogen.plugin@gmail.com"

PLUGINS = [
    {
        "slug": "vent", "pt": "92.7", "ph": "5.65", "plaque": "FAN clipper", "vignette": "shot-vent-agua.jpg", "nom": "VENT", "role": "Clipper", "prix": "10",
        "piece": "#25a35a",
        "titre": "VENT, le clipper qui range les basses — AUDIOGEN",
        "desc": "VENT est un clipper VST3 pour Windows qui sépare le grave du reste du spectre, le clippe à part et lui rend le gain pris. Les crêtes sont matées sans perte de niveau. Gratuit.",
        "ld": "Clipper qui sépare le grave du reste du spectre, le clippe à part et lui rend le gain pris : les crêtes sont matées sans perte de niveau. Trois pièces : AGUA, Bureau, Backrooms.",
        "what": "Un clipper qui range les basses avant de taper.",
        "corps": "La plupart des clippers écrasent tout le spectre en même temps, et c'est le bas qui mange la réserve. VENT sépare le grave du reste, le clippe à part, puis lui rend le gain qu'il lui a pris : les crêtes sont matées, le niveau ne bouge pas, et le haut du spectre reste intact.",
        "w": 1040, "h": 1457,
        "rooms": [
            ("AGUA", "", "#2fd7ff", "shot-vent-agua.jpg", False),
            ("BUREAU", "", "#25a35a", "shot-vent-bureau.jpg", True),
            ("BACKROOMS", "", "#ffa21a", "shot-vent-backrooms.jpg", False),
        ],
        "specs": [("Réglage", "Un potard de mix, de 0 à 100"),
                  ("Latence", "Aucune"),
                  ("Format", "VST3, Windows 64 bits")],
        "carte": "Il sépare le grave du reste avant de taper, pour que les crêtes soient matées sans que le niveau bouge.",
    },
    {
        "slug": "echo", "pt": "64.58", "ph": "4.6", "plaque": "Reverb", "vignette": "shot-echo-backrooms.jpg", "nom": "ECHO", "role": "Reverb", "prix": "15",
        "piece": "#3fa9ff",
        "titre": "ECHO, la reverb à plateau Dattorro — AUDIOGEN",
        "desc": "ECHO est une reverb VST3 pour Windows bâtie sur le plateau en huit de Jon Dattorro, avec égaliseur dynamique et trois pièces mesurées au T60. Gratuit.",
        "ld": "Reverb bâtie sur le plateau en huit de Jon Dattorro (1997), avec égaliseur dynamique intégré. Trois pièces mesurées : Matt, Crystal, Backrooms.",
        "what": "Trois pièces, et un plateau sous le capot.",
        "corps": "La queue est construite sur le plateau en huit de Jon Dattorro, publié en 1997, l'architecture de référence des reverbs à boucle d'allpass. Longueurs de lignes, coefficients de diffusion et prises de sortie sont ceux du papier, recalés sur ta fréquence d'échantillonnage. Un égaliseur dynamique est posé dessus, pour creuser la reverb là où la voix passe.",
        "w": 1040, "h": 1742,
        "rooms": [
            ("MATT", "0,34 s", "#ffd21a", "shot-echo-matt.jpg", False),
            ("CRYSTAL", "5,4 s", "#3fa9ff", "shot-echo-crystal.jpg", False),
            ("BACKROOMS", "2,9 s", "#3ddc84", "shot-echo-backrooms.jpg", True),
        ],
        "specs": [("Réglage", "Un potard de mix, plus l'EQ si tu y tiens"),
                  ("Pièces", "T60 mesuré, niveau égalisé entre les trois"),
                  ("Format", "VST3, Windows 64 bits")],
        "carte": "Une queue construite sur le plateau en huit de Dattorro, avec un égaliseur dynamique posé dessus pour laisser passer la voix.",
    },
    {
        "slug": "bback", "pt": "92.9", "ph": "5.6", "plaque": "Multi-effet", "vignette": "shot-bback-grunt.jpg", "nom": "BBACK", "role": "Multi-effet", "prix": "10",
        "piece": "#d8a14a",
        "titre": "BBACK, le multi-effet pour les voix de back — AUDIOGEN",
        "desc": "BBACK est un multi-effet VST3 pour Windows qui place les voix de back derrière le lead : couleur, filtre, delay synchronisé au tempo et stéréo, en trois scènes. Gratuit.",
        "ld": "Multi-effet pour voix de back : couleur, filtre, delay synchronisé au tempo de l'hôte et stéréo. Trois scènes : GRUNT, MORDOR, VICE.",
        "what": "Pour mettre les backs derrière le lead, d'un geste.",
        "corps": "Quatre étages dans l'ordre : couleur, filtre, delay et stéréo. Le filtre est le plus important, c'est lui qui recule les voix sans les rendre sourdes. Le delay se cale tout seul sur le tempo de ton projet, sans rien à régler. Trois scènes selon ce que tu doubles : rap, crié, ou R&B.",
        "w": 1040, "h": 1480,
        "rooms": [
            ("GRUNT", "1/16", "#d8a14a", "shot-bback-grunt.jpg", True),
            ("MORDOR", "1/8", "#ff5a1f", "shot-bback-mordor.jpg", False),
            ("VICE", "1/4", "#ff6ec7", "shot-bback-vice.jpg", False),
        ],
        "specs": [("Réglages", "Dose et panoramique"),
                  ("Tempo", "Delay synchro au BPM"),
                  ("Format", "VST3, Windows 64 bits")],
        "carte": "Quatre étages dans l'ordre, et un filtre qui recule les voix sans les rendre sourdes. Le delay se cale seul sur ton tempo.",
    },
]

PRINCIPE = [
    ("#28c840", "Un potard",
     "Un seul réglage qui compte, de 0 à 100. À 0, le son qui ressort est exactement celui qui rentre. Pas « presque », exactement."),
    ("#3fa9ff", "Trois presets",
     "Chaque plugin a trois caractères, pensés pour une matière précise. On en choisit un, on ne le bricole pas."),
    ("#ffa21a", "Réglé à la mesure",
     "Les temps de réverbération, les taux de distorsion et les niveaux ne sont pas posés à l'oreille. Ils sont mesurés, et vérifiés à chaque version."),
    ("#ff5f57", "Même niveau",
     "Changer de pièce ne change pas le volume. Ce que tu entends, c'est la couleur, pas un gain qui t'embrouille."),
]

QUESTIONS = [
    ("Avec quels logiciels ça marche ?",
     "Avec tout hôte VST3 64 bits sous Windows : FL Studio, Ableton Live, Cubase, Reaper, Studio One, Bitwig, Mixcraft."),
    ("Et sur Mac ?",
     "Pas encore. Les versions macOS, en VST3 et en AU, signées et notarisées par Apple, sont en préparation."),
    ("Qu'est-ce qui se passe quand le potard est à zéro ?",
     "Rien. Le son qui sort est exactement celui qui entre, à l'échantillon près."),
    ("Pourquoi c'est gratuit ?",
     "Parce que je les ai faits pour moi d'abord, et que les sortir ne me coûte rien de plus. "
     "Il n'y a pas de version payante derrière, pas de publicité, et l'adresse mail demandée au "
     "téléchargement ne sert qu'à prévenir des mises à jour. Si un plugin te sert et que tu veux "
     f'soutenir la suite, il y a <a href="{KOFI}" rel="noopener">un Ko-fi</a>, sans aucune obligation.'),
]

# Le mot, en SVG : le AUD plein, IOGEN en contour seul. Le creux est une vraie
# decoupe (masque), pas un remplissage a la couleur du fond : il laisse donc
# passer la photo qui bouge derriere. La couleur vient de currentColor.
MOT_SVG = '<svg class="mot-svg" viewBox="-25.0 -39.0 4204.7 738.0" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AUDIOGEN"><defs><mask id="mq-h" maskUnits="userSpaceOnUse" x="-25.0" y="-39.0" width="4204.7" height="738.0"><g transform="translate(0,660) scale(1,-1)"><path d="M1594.02 0V660H1758.02V0ZM2060.6800000000003 -14Q1988.68 -14 1930.68 8.0Q1872.68 30 1831.18 73.0Q1789.68 116 1767.68 179.5Q1745.68 243 1745.68 327Q1745.68 445 1787.18 521.5Q1828.68 598 1901.68 636.0Q1974.68 674 2066.6800000000003 674Q2137.6800000000003 674 2195.6800000000003 652.0Q2253.6800000000003 630 2295.1800000000003 587.0Q2336.6800000000003 544 2359.1800000000003 479.5Q2381.6800000000003 415 2381.6800000000003 331Q2381.6800000000003 244 2358.1800000000003 179.5Q2334.6800000000003 115 2292.1800000000003 72.0Q2249.6800000000003 29 2190.6800000000003 7.5Q2131.6800000000003 -14 2060.6800000000003 -14ZM2065.6800000000003 112Q2114.6800000000003 112 2148.1800000000003 136.5Q2181.6800000000003 161 2199.1800000000003 207.5Q2216.6800000000003 254 2216.6800000000003 321Q2216.6800000000003 392 2198.6800000000003 441.5Q2180.6800000000003 491 2146.1800000000003 516.5Q2111.6800000000003 542 2061.6800000000003 542Q2013.68 542 1980.18 517.5Q1946.68 493 1928.68 445.5Q1910.68 398 1910.68 329Q1910.68 277 1921.18 236.5Q1931.68 196 1950.68 168.5Q1969.68 141 1999.18 126.5Q2028.68 112 2065.6800000000003 112ZM2655.34 -14Q2574.34 -14 2509.34 23.0Q2444.34 60 2406.84 134.5Q2369.34 209 2369.34 322Q2369.34 405 2390.84 470.0Q2412.34 535 2455.34 580.5Q2498.34 626 2560.84 650.0Q2623.34 674 2705.34 674Q2767.34 674 2817.84 660.0Q2868.34 646 2905.34 620.0Q2942.34 594 2962.84 558.0Q2983.34 522 2984.34 477L2832.34 430Q2831.34 467 2813.34 492.0Q2795.34 517 2765.34 530.5Q2735.34 544 2698.34 544Q2646.34 544 2610.84 520.5Q2575.34 497 2556.84 449.0Q2538.34 401 2538.34 329Q2538.34 275 2548.84 234.5Q2559.34 194 2580.34 167.0Q2601.34 140 2631.84 126.5Q2662.34 113 2704.34 113Q2746.34 113 2776.84 126.0Q2807.34 139 2825.34 166.0Q2843.34 193 2844.34 235H2727.34V349H3004.34V221V0H2894.34L2892.34 165H2872.34Q2855.34 107 2828.34 67.0Q2801.34 27 2759.34 6.5Q2717.34 -14 2655.34 -14ZM2992.0 0V660H3154.0V0ZM3109.0 0V130H3516.0V0ZM3109.0 274V391H3465.0V274ZM3109.0 531V660H3513.0V531ZM3503.66 0V660H3712.66L3995.66 217H4007.66L3997.66 660H4154.66V0H3965.66L3662.66 468H3651.66L3660.66 0Z M3435.0 391H3584.66V274H3435.0Z" fill="#000" stroke="#fff" stroke-width="50" paint-order="stroke fill"/></g><g fill="#fff"><g transform="scale(6.6000)"><g transform="translate(-2.84,-7.27) scale(0.8865)"><path d="M45.1 8.2a5.5 5.5 0 0 1 9.8 0l41.9 106.6a4.6 4.6 0 0 1-4.3 6.2H7.5a4.6 4.6 0 0 1-4.3-6.2z"/></g><g transform="translate(75.2,0) scale(1.6667)"><path d="M0 0h48v36a24 24 0 0 1-48 0z"/><path d="M51 0h18a30 30 0 0 1 0 60H51z"/></g></g></g></mask></defs><rect x="-25.0" y="-39.0" width="4204.7" height="738.0" fill="currentColor" mask="url(#mq-h)"/></svg>'
MOT_PIED = '<svg class="mot-svg" viewBox="-25.0 -39.0 4204.7 738.0" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AUDIOGEN"><defs><mask id="mq-p" maskUnits="userSpaceOnUse" x="-25.0" y="-39.0" width="4204.7" height="738.0"><g transform="translate(0,660) scale(1,-1)"><path d="M1594.02 0V660H1758.02V0ZM2060.6800000000003 -14Q1988.68 -14 1930.68 8.0Q1872.68 30 1831.18 73.0Q1789.68 116 1767.68 179.5Q1745.68 243 1745.68 327Q1745.68 445 1787.18 521.5Q1828.68 598 1901.68 636.0Q1974.68 674 2066.6800000000003 674Q2137.6800000000003 674 2195.6800000000003 652.0Q2253.6800000000003 630 2295.1800000000003 587.0Q2336.6800000000003 544 2359.1800000000003 479.5Q2381.6800000000003 415 2381.6800000000003 331Q2381.6800000000003 244 2358.1800000000003 179.5Q2334.6800000000003 115 2292.1800000000003 72.0Q2249.6800000000003 29 2190.6800000000003 7.5Q2131.6800000000003 -14 2060.6800000000003 -14ZM2065.6800000000003 112Q2114.6800000000003 112 2148.1800000000003 136.5Q2181.6800000000003 161 2199.1800000000003 207.5Q2216.6800000000003 254 2216.6800000000003 321Q2216.6800000000003 392 2198.6800000000003 441.5Q2180.6800000000003 491 2146.1800000000003 516.5Q2111.6800000000003 542 2061.6800000000003 542Q2013.68 542 1980.18 517.5Q1946.68 493 1928.68 445.5Q1910.68 398 1910.68 329Q1910.68 277 1921.18 236.5Q1931.68 196 1950.68 168.5Q1969.68 141 1999.18 126.5Q2028.68 112 2065.6800000000003 112ZM2655.34 -14Q2574.34 -14 2509.34 23.0Q2444.34 60 2406.84 134.5Q2369.34 209 2369.34 322Q2369.34 405 2390.84 470.0Q2412.34 535 2455.34 580.5Q2498.34 626 2560.84 650.0Q2623.34 674 2705.34 674Q2767.34 674 2817.84 660.0Q2868.34 646 2905.34 620.0Q2942.34 594 2962.84 558.0Q2983.34 522 2984.34 477L2832.34 430Q2831.34 467 2813.34 492.0Q2795.34 517 2765.34 530.5Q2735.34 544 2698.34 544Q2646.34 544 2610.84 520.5Q2575.34 497 2556.84 449.0Q2538.34 401 2538.34 329Q2538.34 275 2548.84 234.5Q2559.34 194 2580.34 167.0Q2601.34 140 2631.84 126.5Q2662.34 113 2704.34 113Q2746.34 113 2776.84 126.0Q2807.34 139 2825.34 166.0Q2843.34 193 2844.34 235H2727.34V349H3004.34V221V0H2894.34L2892.34 165H2872.34Q2855.34 107 2828.34 67.0Q2801.34 27 2759.34 6.5Q2717.34 -14 2655.34 -14ZM2992.0 0V660H3154.0V0ZM3109.0 0V130H3516.0V0ZM3109.0 274V391H3465.0V274ZM3109.0 531V660H3513.0V531ZM3503.66 0V660H3712.66L3995.66 217H4007.66L3997.66 660H4154.66V0H3965.66L3662.66 468H3651.66L3660.66 0Z M3435.0 391H3584.66V274H3435.0Z" fill="#000" stroke="#fff" stroke-width="50" paint-order="stroke fill"/></g><g fill="#fff"><g transform="scale(6.6000)"><g transform="translate(-2.84,-7.27) scale(0.8865)"><path d="M45.1 8.2a5.5 5.5 0 0 1 9.8 0l41.9 106.6a4.6 4.6 0 0 1-4.3 6.2H7.5a4.6 4.6 0 0 1-4.3-6.2z"/></g><g transform="translate(75.2,0) scale(1.6667)"><path d="M0 0h48v36a24 24 0 0 1-48 0z"/><path d="M51 0h18a30 30 0 0 1 0 60H51z"/></g></g></g></mask></defs><rect x="-25.0" y="-39.0" width="4204.7" height="738.0" fill="currentColor" mask="url(#mq-p)"/></svg>'
MONOGRAMME = '<svg class="aud-svg" viewBox="-1 -1 247 102" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AUDIOGEN"><g fill="currentColor"><g transform="translate(-2.84,-7.27) scale(0.8865)"><path d="M45.1 8.2a5.5 5.5 0 0 1 9.8 0l41.9 106.6a4.6 4.6 0 0 1-4.3 6.2H7.5a4.6 4.6 0 0 1-4.3-6.2z"/></g><g transform="translate(75.2,0) scale(1.6667)"><path d="M0 0h48v36a24 24 0 0 1-48 0z"/><path d="M51 0h18a30 30 0 0 1 0 60H51z"/></g></g></svg>'
MOT = MOT_SVG
MOT_HERO = MOT_SVG + '<sup class="rm">\u2122</sup>'


def tete(titre, desc, canon, image, ld_blocs, partage=None):
    partage = partage or titre
    ld = json.dumps({"@context": "https://schema.org", "@graph": ld_blocs},
                    ensure_ascii=False, separators=(",", ":"))
    return f"""<!DOCTYPE html>
<html lang="fr" data-theme="nuit">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="author" content="AUDIOGEN">
<meta name="robots" content="index,follow">
<meta name="google-site-verification" content="mzxFbqCSR3H7-9XZ5SWn6BYe-lM--ZNvp41mlciJV7A">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#16120e">

<meta property="og:type" content="website">
<meta property="og:site_name" content="AUDIOGEN">
<meta property="og:locale" content="fr_FR">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{partage}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{partage}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/{image}">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,800&family=Instrument+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='20' cy='32' r='11' fill='%2328c840'/%3E%3Ccircle cx='46' cy='32' r='11' fill='%23ff5f57'/%3E%3C/svg%3E">
<link rel="stylesheet" href="/style.css">

<script type="application/ld+json">{ld}</script>
</head>
"""


def fond():
    return ('<div class="fond" aria-hidden="true">'
            '<div class="piece"></div><div class="voile"></div></div>')


def barre(actif=None):
    liens = []
    for p in PLUGINS:
        cur = ' aria-current="page"' if actif == p["slug"] else ""
        liens.append(f'<a href="/{p["slug"]}/" style="--c:{p["piece"]}"{cur}>{p["nom"]}</a>')
    cur = ' aria-current="page"' if actif == "principe" else ""
    liens.append(f'<a href="/principe/"{cur}>Questions</a>')
    return f"""<header class="bar">
  <div class="wrap">
    <a class="brand" href="/"><b class="logo">{MONOGRAMME}</b></a>
    <nav class="nav">{''.join(liens)}</nav>
  </div>
</header>
"""


def pied():
    return f"""<footer id="contact">
  <div class="wrap">
    <div>
      <span class="dots sm" style="margin-bottom:12px"><i class="g"></i><i class="r"></i></span>
      <div class="nom logo">{MOT_PIED}</div>
      <div style="margin-top:6px">Plugins audio</div>
    </div>
    <div class="liens">
      <div>Une question, un bug, une idée</div>
      <a href="mailto:{MAIL}">{MAIL}</a>
      <a href="/#conditions">Conditions</a>
      <a href="{KOFI}" rel="noopener">Me soutenir</a>
    </div>
    <p class="fine">Les plugins sont gratuits, livrés en VST3 64 bits pour Windows. Les versions macOS, en VST3 et en AU, sont en préparation. Le téléchargement demande une adresse mail, qui sert uniquement à prévenir des mises à jour.</p>
  </div>
</footer>
<script src="/site.js"></script>
</body>
</html>
"""


def bloc_pieces(p):
    out = []
    for nom, duree, coul, shot, actif in p["rooms"]:
        d = f'<span class="duree">{duree}</span>' if duree else ""
        out.append(
            f'<button class="room" type="button" aria-pressed="{str(actif).lower()}"'
            f' aria-label="{nom.title()}"'
            f' data-shot="/{shot}" data-piece="{coul}"'
            f' data-alt="Interface du plugin {p["nom"]} sur la pièce {nom.title()}">'
            f'<i style="background:{coul};color:{coul}"></i>{nom}{d}</button>'
        )
    return "\n        ".join(out)


VIGNETTES = {
    "vent":  {"echo": "shot-echo-backrooms.jpg", "bback": "shot-bback-grunt.jpg"},
    "echo":  {"vent": "shot-vent-agua.jpg",      "bback": "shot-bback-mordor.jpg"},
    "bback": {"vent": "shot-vent-backrooms.jpg", "echo": "shot-echo-matt.jpg"},
}


def page_plugin(p):
    canon = f"{SITE}/{p['slug']}/"
    actif_shot = next(r for r in p["rooms"] if r[4])[3]
    ld = [
        {"@type": "Product", "name": p["nom"], "category": "Plugin audio VST3",
         "description": p["ld"], "image": f"{SITE}/{actif_shot}",
         "brand": {"@type": "Brand", "name": "AUDIOGEN"},
         "operatingSystem": "Windows 64 bits",
         "offers": {"@type": "Offer", "url": canon, "price": "0",
                    "priceCurrency": "EUR",
                    "availability": "https://schema.org/InStock"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "AUDIOGEN", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["nom"], "item": canon}]},
    ]
    specs = "\n        ".join(
        f"<dt>{d}</dt><dd>{v}</dd>" for d, v in p["specs"])
    autres = [q for q in PLUGINS if q["slug"] != p["slug"]]
    cartes = "\n      ".join(
        f'<a class="carte" href="/{q["slug"]}/" style="--piece:{q["piece"]}" '
        f'aria-label="{q["nom"]}, {q["role"].lower()}"><div class="face">'
        f'<img src="/{VIGNETTES[p["slug"]][q["slug"]]}" alt="Interface du plugin {q["nom"]}" '
        f'width="{q["w"]}" height="{q["h"]}"></div></a>'
        for q in autres)
    cartes += '\n      <div class="carte venir"><div class="face"><b>\u00c0 venir</b></div></div>'

    return tete(p["titre"], p["desc"], canon, actif_shot, ld) + f"""<body style="--page:{p['piece']}">
{barre(p['slug'])}
{fond()}
<main>
<article class="prod" style="--piece:{p['piece']}">
  <div class="wrap">
    <div class="grid">
      <div class="shot">
        <img src="/{actif_shot}" alt="Interface du plugin {p['nom']}" width="{p['w']}" height="{p['h']}">
        <div class="rooms" role="group" aria-label="Presets de {p['nom']}" style="--pt:{p['pt']}%;--ph:{p['ph']}%">
        {bloc_pieces(p)}
        </div>
      </div>
      <div>
        <h1>{p['nom']}</h1>
        <p class="role-gros">{p['plaque']}</p>
        <dl class="specs">
        {specs}
        </dl>
        <div class="buy" data-buy="{p['nom']}"></div>
      </div>
    </div>
  </div>
</article>

<section class="bloc">
  <div class="wrap">
    <div class="trio-grid">
      {cartes}
    </div>
  </div>
</section>
</main>
{pied()}"""


def page_accueil():
    canon = SITE + "/"
    titre = "AUDIOGEN — plugins audio"
    partage = ("AUDIOGEN, plugins audio VST3 : clipper, reverb "
               "et multi-effet pour les backs")
    desc = ("Trois plugins VST3 gratuits pour Windows : VENT (clipper qui range les basses), "
            "ECHO (reverb à plateau Dattorro) et BBACK (multi-effet pour voix de back). "
            "Un seul potard, trois pièces, réglages mesurés.")
    ld = [
        {"@type": "Organization", "@id": SITE + "/#audiogen", "name": "AUDIOGEN",
         "url": canon, "email": MAIL,
         "description": "Éditeur de plugins audio VST3 : clipper, reverb et traitement de voix de back.",
         "address": {"@type": "PostalAddress", "addressLocality": "Paris", "addressCountry": "FR"}},
        {"@type": "ItemList", "name": "Plugins AUDIOGEN", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/{p['slug']}/", "name": p["nom"]}
            for i, p in enumerate(PLUGINS)]},
    ]

    colonnes = "\n      ".join(
        f'<div><span class="pastille" style="--p:{c}"></span><h3>{t}</h3><p>{x}</p></div>'
        for c, t, x in PRINCIPE)

    faq = "\n      ".join(f"<div><dt>{q}</dt><dd>{r}</dd></div>" for q, r in QUESTIONS)

    return tete(titre, desc, canon, "shot-bback-grunt.jpg", ld, partage) + f"""<body style="--page:{MARQUE}">
{barre()}
{fond()}
<main>
<section class="hero" id="top">
  <div class="wrap hero-grid">
    <div id="titre">
      <span class="dots"><i class="g"></i><i class="r"></i></span>
      <h1 class="logo">{MOT_HERO}</h1>
      <p class="lede">PLUGIN</p>
      <div class="meta-row">
        <span class="tag">VST3 pour Windows 64 bits</span>
      </div>
    </div>
    <div class="pile" id="pile">
      <a href="/vent/" aria-label="VENT, clipper"><img src="/shot-vent-agua.jpg" alt="Interface du plugin VENT" width="1040" height="1457"></a>
      <a href="/echo/" aria-label="ECHO, reverb"><img src="/shot-echo-crystal.jpg" alt="Interface du plugin ECHO" width="1040" height="1742"></a>
      <a href="/bback/" aria-label="BBACK, multi-effet"><img src="/shot-bback-vice.jpg" alt="Interface du plugin BBACK" width="1040" height="1480"></a>
    </div>
  </div>
</section>

</main>

<section class="apres" id="conditions" hidden>
  <div class="wrap">
    <h2>Conditions</h2>
    <dl class="cgv">
      <div><dt>Le prix</dt><dd>Il n'y en a pas. Les trois plugins sont gratuits, sans version limitée, sans compte à créer, sans date d'expiration. Si l'un d'eux te sert et que tu veux soutenir la suite, il y a <a href="{KOFI}" rel="noopener">un Ko-fi</a>, sans aucune obligation.</dd></div>
      <div><dt>Ce que tu as le droit d'en faire</dt><dd>Les utiliser sur tes machines, pour tes projets, y compris commerciaux : ce que tu produis avec est à toi, sans royalties ni mention à faire. Ce que tu ne peux pas faire, c'est les revendre, les remettre en téléchargement ailleurs ou les intégrer à un autre produit.</dd></div>
      <div><dt>Ton adresse mail</dt><dd>Elle est demandée avant le téléchargement et conservée pour une seule chose : prévenir des mises à jour et des prochains plugins. Elle n'est ni vendue, ni transmise, ni utilisée pour autre chose. Pour être retiré de la liste, écris à <a href="mailto:{MAIL}">{MAIL}</a> et c'est fait le jour même.</dd></div>
      <div><dt>Compatibilité</dt><dd>VST3 64 bits pour Windows uniquement. Il n'y a pas de version macOS à ce jour.</dd></div>
      <div><dt>Garantie</dt><dd>Aucune, au sens juridique : c'est gratuit et fourni tel quel. En pratique, si un plugin ne s'ouvre pas chez toi ou fait n'importe quoi, écris-moi, ça m'intéresse de le réparer.</dd></div>
      <div><dt>Contact</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
    </dl>
    <p style="margin-top:34px"><a class="btn" href="#top">Retour au site</a></p>
  </div>
</section>
{pied()}"""


def page_principe():
    canon = SITE + "/principe/"
    ld = [{"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in QUESTIONS]}]
    colonnes = "\n      ".join(
        f'<div><span class="pastille" style="--p:{c}"></span><h3>{t}</h3><p>{x}</p></div>'
        for c, t, x in PRINCIPE)
    faq = "\n      ".join(f"<div><dt>{q}</dt><dd>{r}</dd></div>" for q, r in QUESTIONS)
    return tete("Le principe — AUDIOGEN",
                "Pourquoi les plugins AUDIOGEN n\u2019ont qu\u2019un seul potard, et les questions "
                "qu\u2019on pose avant d\u2019acheter : compatibilit\u00e9, licence, installation.",
                canon, "shot-echo-crystal.jpg", ld) + f"""<body style="--page:{MARQUE}">
{barre("principe")}
{fond()}
<main>
<section class="bloc tete-page">
  <div class="wrap">
    <h1>Le principe</h1>
    <div class="cols">
      {colonnes}
    </div>
  </div>
</section>

<section class="bloc" id="questions">
  <div class="wrap">
    <h2>Questions</h2>
    <dl class="qr">
      {faq}
    </dl>
  </div>
</section>
</main>
""" + pied()


def sitemap():
    urls = [SITE + "/"] + [f"{SITE}/{p['slug']}/" for p in PLUGINS] + [SITE + "/principe/"]
    corps = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-28</lastmod>\n"
        f"    <changefreq>weekly</changefreq>\n  </url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + corps + "\n</urlset>\n")


def main():
    (RACINE / "index.html").write_text(page_accueil(), encoding="utf-8")
    for p in PLUGINS:
        d = RACINE / p["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page_plugin(p), encoding="utf-8")
    d = RACINE / "principe"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page_principe(), encoding="utf-8")
    (RACINE / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print("accueil + " + ", ".join(p["slug"] for p in PLUGINS) + " + sitemap")


if __name__ == "__main__":
    main()
