"""Dessine toutes les images du profil (thème clair + thème sombre).

Usage : python3 .github/scripts/profil.py
Les SVG sont écrits dans assets/. Aucune dépendance.

Contraintes GitHub prises en compte :
  - les SVG sont affichés via <img> : pas de JavaScript, seulement CSS + SMIL ;
    la police des titres est intégrée à chaque image (serveur/lib/police.json) ;
  - l'état « au repos » de chaque animation est l'état final, pour que tout
    reste lisible avec prefers-reduced-motion ;
  - le texte est volontairement grand : l'image est réduite à ~360 px sur mobile.
"""
import base64
import glob
import json
import math
import os
import shutil
from xml.sax.saxutils import escape as esc

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets")

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Inter, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', 'DejaVu Sans Mono', Menlo, monospace"

with open(os.path.join(ROOT, "serveur", "lib", "police.json"), encoding="utf-8") as f:
    POLICE = json.load(f)
DISPLAY = "'Bricolage Grotesque', " + SANS
GABARIT = False  # True : police et captures sont remplacées par des marqueurs, remplis par serveur/api/img.js

PAL = {
    "dark": dict(
        bg="#0B1220", panel="#0F1729", panel2="#131D33", line="#22304D", grid="#1A2742",
        text="#EEF3FA", muted="#8A9BB8", faint="#5C6E8F", orange="#FF6A13", orange2="#FF9A5C",
        blue="#4A92FF", green="#3FB950", glow=".18", bar="#0E1626",
        kw="#FF7B3A", str="#7EE787", prop="#9CC4FF", typ="#F2CC60", pun="#8A9BB8", com="#5C6E8F",
    ),
    "light": dict(
        bg="#F7F4EE", panel="#FFFFFF", panel2="#FBF9F5", line="#E3DCCF", grid="#E9E3D8",
        text="#14213D", muted="#5B6B85", faint="#97A3B6", orange="#F0600F", orange2="#F58A4B",
        blue="#1D5FA3", green="#1A7F37", glow=".12", bar="#EFE9DD",
        kw="#D2500A", str="#1A7F37", prop="#1D5FA3", typ="#9A6700", pun="#5B6B85", com="#97A3B6",
    ),
}

# ─────────────────────────────────────────── version anglaise du profil ──
LANG = "fr"
EN = {
    "Quatre SaaS en ligne": "Four SaaS, live", "Comment je construis": "How I build", "D'où je viens": "Where I come from",
    "Activité": "Activity", "Laisse ta trace": "Leave your mark", "On en parle ?": "Let's talk?",
    "Peintre en bâtiment et développeur.": "House painter and developer.",
    "Je conçois, code et mets en ligne mes propres SaaS.": "I design, code and ship my own SaaS products.",
    "en ligne": "live", "Ouvrir le site": "Open the site",
    "Bâtiment": "Construction", "Sommeil, sport, nutrition": "Sleep, training, food", "Réseaux sociaux": "Social media",
    "Permis de conduire": "Driving test",
    "Créer son entreprise": "Start a construction", "du bâtiment et faire": "business and write", "des devis conformes.": "compliant quotes.",
    "Un score d'énergie clair": "A clear energy score", "et un conseil concret,": "and one useful tip,", "chaque jour.": "every day.",
    "Dépose tes vidéos,": "Drop your videos,", "elles se publient seules": "they post themselves", "toute la semaine.": "all week long.",
    "S'entraîner autour de": "Practise around your", "son centre d'examen,": "driving test centre,", "avant le jour J.": "before the big day.",
    "Devis": "Quote", "Réfection séjour": "Living room refit", "Préparation": "Surface prep", "Peinture, 2 couches": "Paint, 2 coats",
    "Protection": "Protection", "TVA 10 %": "VAT 10%", "Conforme": "Compliant",
    "Lu": "Mo", "Ma": "Tu", "Me": "We", "Je": "Th", "Ve": "Fr", "Di": "Su",
    "Sommeil": "Sleep", "Sport": "Training", "Repas": "Food",
    "Code": "Code", "Données": "Data", "Hébergement": "Hosting", "Paiement": "Payments", "IA": "AI",
    "Même méthode partout : chaque modification poussée sur GitHub part en ligne toute seule.":
        "Same method everywhere: every change pushed to GitHub goes live on its own.",
    "2024 à 2026": "2024 to 2026", "Juillet 2026": "July 2026", "Septembre 2026": "September 2026", "Décembre 2026": "December 2026",
    "Apprenti peintre": "Apprentice", "en alternance, sur chantier": "house painting, on site",
    "CAP Peinture": "Painting diploma", "obtenu avec mention": "earned with honours", "mon premier SaaS en ligne": "my first live SaaS",
    "sommeil, sport, nutrition": "sleep, training, food", "la publication automatique": "automatic posting",
    "la préparation au permis": "driving test practice",
    "Préparer le support,": "Prep the surface,", "soigner la finition.": "perfect the finish.",
    # descriptions (lecteurs d'écran)
    "Osman, peintre en bâtiment et développeur. Quatre SaaS en ligne : Bâtipro, MyWattUp, PostPilot et Passe au Vert.":
        "Osman, house painter and developer. Four live SaaS products: Bâtipro, MyWattUp, PostPilot and Passe au Vert.",
    "Les outils de chaque SaaS. Bâtipro : React, TypeScript, Supabase, Vercel, Stripe. MyWattUp : JavaScript, Supabase, Vercel, Whop, Groq. "
    "PostPilot : Node.js, Supabase, Railway, Whop, Groq. Passe au Vert : Next.js, React, Supabase, Vercel, Whop, Groq.":
        "The tools behind each SaaS. Bâtipro: React, TypeScript, Supabase, Vercel, Stripe. MyWattUp: JavaScript, Supabase, Vercel, Whop, Groq. "
        "PostPilot: Node.js, Supabase, Railway, Whop, Groq. Passe au Vert: Next.js, React, Supabase, Vercel, Whop, Groq.",
    "Parcours : apprenti peintre en alternance de 2024 à 2026, CAP Peinture obtenu avec mention en 2026, Bâtipro en ligne en juillet 2026, "
    "MyWattUp en septembre 2026, PostPilot et Passe au Vert en décembre 2026.":
        "Path: apprentice painter in work-study from 2024 to 2026, painting diploma with honours in 2026, Bâtipro live in July 2026, "
        "MyWattUp in September 2026, PostPilot and Passe au Vert in December 2026.",
    "Ça claque": "Fire", "Impressionnant": "Mind-blown", "Inspirant": "Inspiring", "Beau boulot": "Nice work",
    "Préparer le support, soigner la finition : au chantier comme dans le code.":
        "Prep the surface, perfect the finish: on site as in code.",
}


def tr(s):
    return EN.get(s, s) if LANG == "en" else s


REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}.rm{display:none}}"


def largeur(s, size):
    """Largeur d'un texte en police de titre (avances relevées dans police.json)."""
    return sum(POLICE["avances"].get(c, .55) for c in s) * size


def svg(w, h, label, body, style="", defs=""):
    label = tr(label)
    if "Bricolage" in body:
        donnees = "__POLICE__" if GABARIT else POLICE["woff2"]
        style = (f"@font-face{{font-family:'Bricolage Grotesque';font-weight:800;"
                 f"src:url(data:font/woff2;base64,{donnees}) format('woff2')}}" + style)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">\n'
            f'<title>{esc(label)}</title>\n<defs>{defs}</defs>\n<style>{style}{REDUCED}</style>\n{body}\n</svg>\n')


def card_bg(p, w, h, glow_at=None):
    """Fond commun : un pan de mur uni, sans décor."""
    defs = f'<clipPath id="card"><rect width="{w}" height="{h}" rx="28"/></clipPath>'
    return defs, (f'<rect width="{w}" height="{h}" rx="28" fill="{p["bg"]}"/>'
                  f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="27.5" fill="none" stroke="{p["line"]}"/>')


BASE_CSS = """
.up{animation:up .8s cubic-bezier(.2,.8,.2,1) both}
@keyframes up{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.pulse{animation:pulse 2s ease-in-out infinite}
@keyframes pulse{50%{opacity:.25}}
"""


def t(x, y, s, size, fill, weight=400, font=SANS, anchor="start", extra=""):
    s = tr(s)
    if weight == 800 and font == SANS:
        font = DISPLAY
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}"{a}{extra}>{esc(s)}</text>')


def pct(sec, cycle):
    return f"{min(max(sec / cycle * 100, 0), 100):.2f}%"


# ───────────────────────────────────────────── le geste : une couche au rouleau ──
def couche(p, W, haut, n, C, debut, passe, fin):
    """Peint un pan de mur en n passes de rouleau, puis le recouvre pour boucler.

    Renvoie (defs, css, peinture, recouvrement, rouleau). Le clip « couche » suit exactement
    le bord du rouleau. Au repos (animations coupées) le mur est peint.
    """
    bh, M, pause = haut / n, 110, .12
    ease = "cubic-bezier(.45,0,.25,1)"
    bandes, caches, css, etapes = [], [], [], []
    for k in range(n):
        s0 = debut + k * (passe + pause)
        droite = k % 2 == 1                  # aller, retour, aller…
        x0, x1 = (W + M, -M) if droite else (-M, W + M)
        bandes.append(f'<rect class="bd bd{k}" x="{-M}" y="{k * bh:.1f}" width="{W + 2 * M}" height="{bh + .6:.1f}"/>')
        caches.append(f'<rect class="rc rc{k} rm" x="0" y="{k * bh:.1f}" width="{W}" height="{bh + .6:.1f}" fill="{p["bg"]}"/>')
        css.append(f".bd{k}{{transform-origin:{'right' if droite else 'left'};animation:bd{k} {C}s infinite}}"
                   f"@keyframes bd{k}{{0%,{pct(s0, C)}{{transform:scaleX(0);animation-timing-function:{ease}}}{pct(s0 + passe, C)},100%{{transform:none}}}}")
        r0 = fin + k * .14
        css.append(f".rc{k}{{animation:rc{k} {C}s infinite}}"
                   f"@keyframes rc{k}{{0%,{pct(r0, C)}{{transform:scaleX(0);animation-timing-function:{ease}}}{pct(r0 + .7, C)},100%{{transform:none}}}}")
        etapes.append(f"{'0%,' if k == 0 else ''}{pct(s0, C)}{{transform:translate({x0}px,{k * bh:.1f}px);animation-timing-function:{ease}}}")
        etapes.append(f"{pct(s0 + passe, C)}{'' if k < n - 1 else ',100%'}{{transform:translate({x1}px,{k * bh:.1f}px)}}")
    css.append(f".bd,.rc{{transform-box:fill-box}}.rc{{transform-origin:left}}.rl{{animation:rl {C}s infinite}}@keyframes rl{{{''.join(etapes)}}}")
    h = bh + 10
    rouleau = f"""<g clip-path="url(#card)" class="rm"><g class="rl">
  <path d="M0 {h - 8:.0f}v26h54v34" fill="none" stroke="{p['muted']}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="43" y="{h + 46:.0f}" width="22" height="104" rx="11" fill="{p['text']}"/>
  <rect x="-25" y="-5" width="50" height="{h:.0f}" rx="13" fill="{p['orange']}"/>
  <rect x="-25" y="-5" width="50" height="{h:.0f}" rx="13" fill="#000" fill-opacity=".2"/>
  <rect x="-15" y="5" width="9" height="{h - 20:.0f}" rx="4.5" fill="#fff" fill-opacity=".28"/>
</g></g>"""
    joints = "".join(f'<rect class="jt" x="0" y="{k * bh - 5:.1f}" width="{W}" height="10" fill="#000"/>' for k in range(1, n))
    css.append(f".jt{{fill-opacity:0;animation:jt {C}s infinite}}@keyframes jt{{0%,{pct(debut + passe, C)}{{fill-opacity:.12}}{pct(debut + n * (passe + pause) + 1.6, C)},100%{{fill-opacity:0}}}}")
    peinture = (f'<g clip-path="url(#card)"><g clip-path="url(#couche)"><rect width="{W}" height="{haut}" fill="{p["orange"]}"/>{joints}</g></g>')
    return f'<clipPath id="couche">{"".join(bandes)}</clipPath>', "".join(css), peinture, f'<g clip-path="url(#card)">{"".join(caches)}</g>', rouleau


# ─────────────────────────────────────────────────────────────── bannière ──
def hero(mode):
    """OSMAN posé au ruban de masquage, peint au rouleau, puis le ruban se décolle lettre par lettre."""
    p = PAL[mode]
    W, H, FH, C = 1200, 560, 372, 16.0
    defs, bg = card_bg(p, W, H)
    cdefs, css, peinture, cache, rouleau = couche(p, W, FH, 3, C, .45, .8, 14.1)
    defs += cdefs
    mot, serre = "OSMAN", -6
    taille = (1086 - serre * 4) / largeur(mot, 1)
    base = FH / 2 + .33 * taille              # hauteur des capitales : 0,66 em
    x = (W - 1086) / 2
    nettes, ruban, kf = [], [], []
    for i, c in enumerate(mot):
        lw = largeur(c, taille)
        cx, cy = x + lw / 2, FH / 2
        def lettre(fill, extra=""):
            return (f'<text x="{x:.1f}" y="{base:.1f}" font-family="{DISPLAY}" font-size="{taille:.1f}" font-weight="800" '
                    f'fill="{fill}"{extra}>{c}</text>')
        nettes.append(lettre(p["bg"]))
        # le pli monte de cy+D à cy-D dans un repère incliné ; la partie décollée est la lettre en miroir
        D, a = 190, -17 + (i % 2) * 5
        s0 = 3.55 + i * .24
        s1 = s0 + 1.05
        defs += f'<clipPath id="k{i}"><rect class="k{i}" x="{cx - 420:.0f}" y="{cy - 1400:.0f}" width="840" height="{1400 + D}"/></clipPath>'
        redresse = f'<g transform="rotate({-a} {cx:.1f} {cy:.1f})">'
        ruban.append(f"""<g class="tp tp{i}"><g transform="rotate({a} {cx:.1f} {cy:.1f})">
  <g clip-path="url(#k{i})">{redresse}{lettre(p['line'])}<g clip-path="url(#couche)">{lettre(p['orange'])}{lettre('#000', ' fill-opacity=".17"')}</g></g></g>
  <g clip-path="url(#k{i})"><g class="pl{i}">{redresse}{lettre(p['muted'])}</g></g></g>
</g></g>""")
        ease = "cubic-bezier(.5,0,.35,1)"
        kf.append(f".k{i}{{animation:k{i} {C}s infinite}}@keyframes k{i}{{0%,{pct(s0, C)}{{transform:none;animation-timing-function:{ease}}}{pct(s1, C)},100%{{transform:translateY({-2 * D}px)}}}}"
                  f".pl{i}{{animation:pl{i} {C}s infinite}}@keyframes pl{i}{{0%,{pct(s0, C)}{{transform:translateY({2 * (cy + D):.1f}px) scaleY(-1);animation-timing-function:{ease}}}{pct(s1, C)},100%{{transform:translateY({2 * (cy - D):.1f}px) scaleY(-1)}}}}"
                  f".tp{i}{{animation:tp{i} {C}s infinite}}@keyframes tp{i}{{0%,{pct(s1 - .4, C)}{{opacity:1}}{pct(s1, C)},{pct(s1 + .1, C)}{{opacity:0}}100%{{opacity:0}}}}")
        x += lw + serre
    # le ruban neuf réapparaît sur le mur recouvert, juste avant la boucle
    x = (W - 1086) / 2
    neuf = []
    for c in mot:
        neuf.append(f'<text x="{x:.1f}" y="{base:.1f}" font-family="{DISPLAY}" font-size="{taille:.1f}" font-weight="800" fill="{p["line"]}">{c}</text>')
        x += largeur(c, taille) + serre
    kf.append(f".nf{{opacity:0;animation:nf {C}s infinite}}@keyframes nf{{0%,{pct(15.2, C)}{{opacity:0}}{pct(15.8, C)},100%{{opacity:1}}}}")
    bas = f"""
<g class="up" style="animation-delay:.2s">
  {t(57, FH + 88, "Peintre en bâtiment et développeur.", 46, p['text'], 800, extra=' letter-spacing="-.6"')}
  {t(58, FH + 136, "Je conçois, code et mets en ligne mes propres SaaS.", 28, p['muted'])}
</g>
<g class="up" style="animation-delay:.35s">
  {t(998, FH + 134, "4", 128, p['orange'], 800, anchor="end")}
  {t(1016, FH + 92, "SaaS", 32, p['text'], 800)}
  {t(1016, FH + 130, "en ligne", 32, p['text'], 800)}
</g>"""
    style = BASE_CSS + css + "".join(kf) + ".tp{opacity:0}@media (prefers-reduced-motion:reduce){.nf{display:none}}"
    corps = (bg + peinture + f'<g clip-path="url(#couche)">{"".join(nettes)}</g>' + f'<g clip-path="url(#card)">{"".join(ruban)}</g>'
             + cache + f'<g class="nf">{"".join(neuf)}</g>' + rouleau + bas)
    return svg(W, H, "Osman, peintre en bâtiment et développeur. Quatre SaaS en ligne : Bâtipro, MyWattUp, PostPilot et Passe au Vert.",
               corps, style, defs)


# ──────────────────────────────────────────────────────── titres de section ──
def titre(mode, title):
    """Un titre et sa plinthe, repeinte en boucle."""
    p = PAL[mode]
    W, H = 1200, 136
    body = f"""
<g class="up">{t(2, 78, title, 64, p['text'], 800, extra=' letter-spacing="-1.2"')}</g>
<rect y="118" width="{W}" height="6" rx="3" fill="{p['line']}"/>
<g clip-path="url(#pl)"><rect class="u" y="118" width="{W}" height="6" fill="{p['orange']}"/></g>"""
    style = BASE_CSS + f""".u{{animation:u 11s .2s infinite both}}
@keyframes u{{0%{{transform:translateX(-{W}px);animation-timing-function:cubic-bezier(.6,0,.15,1)}}16%,82%{{transform:none;animation-timing-function:cubic-bezier(.6,0,.15,1)}}100%{{transform:translateX({W}px)}}}}"""
    return svg(W, H, title, body, style, f'<clipPath id="pl"><rect y="118" width="{W}" height="6" rx="3"/></clipPath>')


# ───────────────────────────────────────────────────────────── cartes projet ──
def image_brute(path, large):
    """Capture déjà optimisée : intégrée telle quelle, renvoie (data-uri, hauteur à cette largeur)."""
    data = open(path, "rb").read()
    w, h = taille_jpeg(data)
    if GABARIT:
        return f"__CAPTURE:{os.path.basename(path)}__", large * h / w
    return "data:image/jpeg;base64," + base64.b64encode(data).decode(), large * h / w


def taille_jpeg(data):
    i = 2
    while i < len(data):
        marque, longueur = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
        if marque in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
        i += 2 + longueur
    raise ValueError("JPEG illisible")


# Un SaaS = une teinte du nuancier, prise dans sa propre identité. Elle ne dépend pas du thème choisi.
PROJETS = {
    "batipro": dict(nom="Bâtipro", secteur="Bâtiment", fond="#2B55E0", encre="#FFFFFF", doux="#DCE4FF", vif="#FFFFFF", sur="#1C3CAB",
                    pitch=["Créer son entreprise", "du bâtiment et faire", "des devis conformes."]),
    "mywattup": dict(nom="MyWattUp", secteur="Sommeil, sport, nutrition", fond="#D4FF3F", encre="#0E1410", doux="#37431A", vif="#0E1410", sur="#D4FF3F",
                     pitch=["Un score d'énergie clair", "et un conseil concret,", "chaque jour."]),
    "postpilot": dict(nom="PostPilot", secteur="Réseaux sociaux", fond="#24187A", encre="#F6F4FF", doux="#C9C3F5", vif="#D4FF3F", sur="#17104F", puce="#6C59F2",
                      pitch=["Dépose tes vidéos,", "elles se publient seules", "toute la semaine."]),
    "passeauvert": dict(nom="Passe au Vert", secteur="Permis de conduire", fond="#0A7748", encre="#FFFFFF", doux="#D3EFE1", vif="#F5C400", sur="#14181F",
                        pitch=["S'entraîner autour de", "son centre d'examen,", "avant le jour J."]),
}


def scene_batipro(d):
    """Un devis qui se remplit ligne par ligne, le total suit, puis le tampon tombe."""
    C = 11.0
    lignes = [("Préparation", "540,00 €", "540,00 €"), ("Peinture, 2 couches", "1 237,50 €", "1 777,50 €"),
              ("Protection", "180,00 €", "1 957,50 €"), ("TVA 10 %", "195,75 €", "2 153,25 €")]
    css, corps, totaux, defs = [], [], [], ""
    for i, (nom, prix, total) in enumerate(lignes):
        y, s = 156 + i * 46, .7 + i * .75
        defs += f'<clipPath id="q{i}"><rect class="q q{i}" x="28" y="{y - 26}" width="304" height="36"/></clipPath>'
        css.append(f".q{i}{{animation:q{i} {C}s infinite}}@keyframes q{i}{{0%,{pct(s, C)}{{transform:scaleX(0);animation-timing-function:cubic-bezier(.5,0,.2,1)}}{pct(s + .6, C)},{pct(10.2, C)}{{transform:none}}{pct(10.7, C)},100%{{transform:scaleX(0)}}}}")
        corps.append(f'<g clip-path="url(#q{i})">{t(28, y, nom, 21, "#3A4660")}{t(332, y, prix, 21, "#0B1330", 600, anchor="end")}</g>'
                     f'<rect x="28" y="{y + 14}" width="304" height="1" fill="#E3E8F2"/>')
        fin = 10.2 if i == 3 else s + .75 + .3
        der = i == 3
        css.append(f".n{i}{{opacity:{1 if der else 0};animation:n{i} {C}s infinite}}@keyframes n{i}{{0%,{pct(s + .29, C)}{{opacity:0;transform:translateY(16px)}}{pct(s + .5, C)},{pct(fin, C)}{{opacity:1;transform:none}}{pct(fin + .2, C)},100%{{opacity:0;transform:translateY(-16px)}}}}")
        totaux.append(f'<g class="n{i}">{t(332, 390, total, 40, "#0B1330", 800, anchor="end")}</g>')
    css.append(f".q{{transform-box:fill-box;transform-origin:left}}.st{{transform-box:fill-box;transform-origin:center;animation:st {C}s infinite}}"
               f"@keyframes st{{0%,{pct(4.3, C)}{{opacity:0;transform:scale(2.1);animation-timing-function:cubic-bezier(.6,0,.9,.4)}}{pct(4.62, C)}{{opacity:1;transform:scale(.94)}}{pct(4.8, C)},{pct(10.2, C)}{{opacity:1;transform:none}}{pct(10.6, C)},100%{{opacity:0;transform:none}}}}"
               f".fe{{animation:fe {C}s infinite}}@keyframes fe{{0%,{pct(4.6, C)}{{transform:none}}{pct(4.7, C)}{{transform:translateY(7px)}}{pct(5, C)},100%{{transform:none}}}}")
    body = f"""<g transform="translate(546 86) rotate(-3 180 214)"><g class="fe">
  <rect x="10" y="14" width="360" height="428" rx="14" fill="#14318F" fill-opacity=".55"/>
  <rect width="360" height="428" rx="14" fill="#FFFFFF"/>
  {t(28, 62, "Devis", 38, "#0B1330", 800)}
  {t(28, 96, "Réfection séjour", 21, "#5B6785")}
  {''.join(corps)}
  {t(28, 388, "Total", 24, "#5B6785")}{''.join(totaux)}
  <g transform="rotate(-9 268 62)"><g class="st"><rect x="196" y="34" width="150" height="50" rx="10" fill="#FFFFFF" stroke="#E4572E" stroke-width="4"/>{t(271, 68, "Conforme", 26, "#E4572E", 800, anchor="middle")}</g></g>
</g></g>"""
    return defs, "".join(css), body


def scene_mywattup(d):
    """Sommeil, sport et repas remplissent l'anneau à tour de rôle ; le score monte d'autant."""
    C, cx, cy, r = 11.0, 724, 300, 138
    parts = [("Sommeil", .30, 0, (612, 108)), ("Sport", .28, .30, (838, 132)), ("Repas", .26, .58, (640, 508))]
    css, arcs, puces = [], [], []
    for i, (nom, part, depart, (px, py)) in enumerate(parts):
        s, w = .6 + i * 1.15, max(largeur(nom, 27), largeur(EN[nom], 27)) + 44
        lon = part * 100 - 2.6
        arcs.append(f'<circle class="a{i}" cx="{cx}" cy="{cy}" r="{r}" pathLength="100" fill="none" stroke="{d["encre"]}" stroke-width="38" '
                    f'stroke-dasharray="{lon:.1f} 100" transform="rotate({-90 + depart * 360:.1f} {cx} {cy})"/>')
        css.append(f".a{i}{{animation:a{i} {C}s infinite}}@keyframes a{i}{{0%,{pct(s + .35, C)}{{stroke-dasharray:0 100;animation-timing-function:cubic-bezier(.4,0,.1,1)}}{pct(s + 1.15, C)},{pct(9.9, C)}{{stroke-dasharray:{lon:.1f} 100;animation-timing-function:ease-in}}{pct(10.6, C)},100%{{stroke-dasharray:0 100}}}}")
        dx, dy = (cx - px) * .22, (cy - py) * .22
        puces.append(f'<g class="u{i}"><rect x="{px - w / 2:.0f}" y="{py - 27}" width="{w:.0f}" height="54" rx="27" fill="{d["encre"]}"/>{t(px, py + 9, nom, 27, d["fond"], 800, anchor="middle")}</g>')
        css.append(f".u{i}{{animation:u{i} {C}s infinite}}@keyframes u{i}{{0%,{pct(s - .3, C)}{{opacity:0;transform:translate({-dx:.0f}px,{-dy:.0f}px);animation-timing-function:cubic-bezier(.2,.8,.2,1)}}{pct(s + .2, C)}{{opacity:1;transform:none;animation-timing-function:ease-in}}"
                   f"{pct(s + .42, C)}{{transform:translate({dx:.0f}px,{dy:.0f}px)}}{pct(s + .9, C)},{pct(9.9, C)}{{opacity:1;transform:none}}{pct(10.4, C)},100%{{opacity:0;transform:none}}}}")
    pas = 150
    bande = "".join(t(cx, cy + 45 + i * pas, n, 132, d["encre"], 800, anchor="middle", extra=' letter-spacing="-5"') for i, n in enumerate(["0", "30", "58", "84"]))
    ease = "animation-timing-function:cubic-bezier(.5,0,.1,1)"
    marches = "".join(f"{pct(.95 + i * 1.15, C)}{{transform:translateY({-i * pas}px);{ease}}}{pct(1.75 + i * 1.15, C)}{{transform:translateY({-(i + 1) * pas}px)}}" for i in range(3))
    css.append(f".od{{transform:translateY({-3 * pas}px);animation:od {C}s infinite}}@keyframes od{{0%{{transform:none}}{marches}{pct(9.9, C)}{{transform:translateY({-3 * pas}px);{ease}}}{pct(10.6, C)},100%{{transform:none}}}}")
    defs = f'<clipPath id="od"><rect x="{cx - 110}" y="{cy - 62}" width="220" height="124"/></clipPath>'
    body = f"""<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{d['encre']}" stroke-opacity=".13" stroke-width="38"/>{''.join(arcs)}
<g clip-path="url(#od)"><g class="od">{bande}</g></g>{''.join(puces)}"""
    return defs, "".join(css), body


def scene_postpilot(d):
    """Une pile de vidéos se distribue sur la semaine ; la ligne du temps passe et publie."""
    C, x0, y0, cw, ch, g = 11.0, 542, 196, 46, 84, 8
    jours = ["Lu", "Ma", "Me", "Je", "Ve", "Sa", "Di"]
    poses = [(0, 0), (1, 1), (2, 0), (3, 2), (4, 1), (5, 0), (6, 2), (0, 2), (2, 2), (4, 0), (6, 1)]
    grille = "".join(f'<rect x="{x0 + c * (cw + g)}" y="{y0 + r * (ch + g)}" width="{cw}" height="{ch}" rx="10" fill="#FFFFFF" fill-opacity=".08"/>' for c in range(7) for r in range(3))
    entete = "".join(t(x0 + c * (cw + g) + cw / 2, y0 - 20, j, 24, d["doux"], 800, anchor="middle") for c, j in enumerate(jours))
    fin_x = 7 * (cw + g)
    px, py = x0 + fin_x / 2 - cw / 2 - 4, 48     # la pile, au-dessus de la semaine
    css, tuiles = [], []
    b0, duree = 3.7, 3.6                       # passage de la ligne du temps
    for i, (c, r) in enumerate(poses):
        x, y, s = x0 + c * (cw + g), y0 + r * (ch + g), .5 + i * .2
        pub = b0 + duree * (c * (cw + g) + cw / 2 + 12) / (fin_x + 16)
        rot = (i * 37) % 24 - 12
        css.append(f".v{i}{{animation:v{i} {C}s infinite}}@keyframes v{i}{{0%,{pct(s, C)}{{transform:translate({px - x:.0f}px,{py - y:.0f}px) rotate({rot}deg);animation-timing-function:cubic-bezier(.3,.9,.25,1)}}{pct(s + .75, C)},{pct(9.7, C)}{{transform:none;opacity:1}}{pct(10.1, C)}{{transform:none;opacity:0}}{pct(10.15, C)}{{transform:translate({px - x:.0f}px,{py - y:.0f}px) rotate({rot}deg);opacity:0}}{pct(10.6, C)},100%{{transform:translate({px - x:.0f}px,{py - y:.0f}px) rotate({rot}deg);opacity:1}}}}"
                   f".w{i}{{animation:w{i} {C}s infinite}}@keyframes w{i}{{0%,{pct(pub, C)}{{opacity:0;transform:scale(.6)}}{pct(pub + .16, C)}{{opacity:1;transform:scale(1.12)}}{pct(pub + .34, C)},{pct(10.1, C)}{{opacity:1;transform:none}}{pct(10.12, C)},100%{{opacity:0}}}}")
        mx, my = x + cw / 2, y + ch / 2
        tuiles.append(f'<g class="v v{i}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="#7566F0" stroke="{d["fond"]}" stroke-width="3"/><path d="M{mx - 7} {my - 11}l18 11-18 11z" fill="#FFFFFF"/>'
                      f'<g class="w w{i}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="{d["vif"]}"/><path d="M{mx - 10} {my + 1}l7 7 13-15" fill="none" stroke="{d["sur"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    css.append(f".v,.w{{transform-box:fill-box;transform-origin:center}}.tl{{animation:tl {C}s infinite}}@keyframes tl{{0%,{pct(b0 - .2, C)}{{transform:none;opacity:0}}{pct(b0, C)}{{transform:none;opacity:1;animation-timing-function:linear}}{pct(b0 + duree, C)}{{transform:translateX({fin_x + 8}px);opacity:1}}{pct(b0 + duree + .25, C)},100%{{transform:translateX({fin_x + 8}px);opacity:0}}}}")
    ligne = f'<g class="tl rm"><rect x="{x0 - 10}" y="{y0 - 8}" width="4" height="{3 * (ch + g) + 8}" rx="2" fill="#FFFFFF"/><circle cx="{x0 - 8}" cy="{y0 - 8}" r="8" fill="#FFFFFF"/></g>'
    return "", "".join(css), entete + grille + "".join(tuiles[::-1]) + ligne


def scene_passeauvert(d):
    """Le trajet se trace depuis le centre d'examen, les panneaux sortent au passage, le feu passe au vert."""
    C = 11.0
    pts = [(590, 470), (590, 330), (690, 262), (668, 150), (806, 118), (862, 236), (790, 330), (838, 470), (590, 470)]
    longs = [((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5 for a, b in zip(pts, pts[1:])]
    tot = sum(longs)
    frac = [sum(longs[:i]) / tot for i in range(len(pts))]
    s0, s1, attente, s2 = .5, 5.6, 1.3, 8.6      # départ, arrivée au feu, attente au rouge, retour au centre
    feu = frac[7] - .035
    def moment(f):
        return s0 + (s1 - s0) * f / feu
    chemin = "M" + "L".join(f"{x} {y}" for x, y in pts)
    tk = [0, s0 / C, s1 / C, (s1 + attente) / C, s2 / C, 1]
    kp = [0, 0, feu, feu, 1, 1]
    lst = lambda v: ";".join(f"{q:.4f}" for q in v)
    css = [f".tr{{stroke-dasharray:100 100;animation:tr {C}s infinite linear}}@keyframes tr{{0%,{pct(s0, C)}{{stroke-dashoffset:100}}{pct(s1, C)},{pct(s1 + attente, C)}{{stroke-dashoffset:{100 - feu * 100:.2f}}}{pct(s2, C)},{pct(10.1, C)}{{stroke-dashoffset:0;opacity:1}}{pct(10.5, C)},100%{{stroke-dashoffset:0;opacity:0}}}}"]
    rues = "M520 330H900M590 40V600M690 60V262L620 420V600M520 210L668 150L900 60M862 40V236L900 262M838 330V600M520 470H900M520 552H900M790 330L690 262"
    panneaux = []
    def panneau(i, x, y, dessin, f):
        m = moment(f)
        panneaux.append(f'<g transform="translate({x} {y})"><g class="pn p{i}">{dessin}</g></g>')
        css.append(f".p{i}{{animation:p{i} {C}s infinite}}@keyframes p{i}{{0%,{pct(m - .15, C)}{{transform:scale(0);animation-timing-function:cubic-bezier(.3,1.7,.5,1)}}{pct(m + .35, C)},{pct(10.1, C)}{{transform:none;animation-timing-function:ease-in}}{pct(10.4, C)},100%{{transform:scale(0)}}}}")
    octo = " ".join(f"{40 * math.cos(math.radians(22.5 + 45 * k)):.1f},{40 * math.sin(math.radians(22.5 + 45 * k)):.1f}" for k in range(8))
    panneau(0, 632, 214, f'<polygon points="{octo}" fill="#D0202E" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>' + t(0, 8, "STOP", 23, "#FFFFFF", 800, anchor="middle"), frac[2])
    panneau(1, 742, 78, '<path d="M-38-30H38L0 36z" fill="#FFFFFF" stroke="#D0202E" stroke-width="10" stroke-linejoin="round"/>', frac[4] - .06)
    fleche = '<path d="M-17-9a19 19 0 0 1 28-6M14 8a19 19 0 0 1-26 9" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/><path d="M8-25l9 11-14 4zM-9 27l-9-11 14-4z" fill="#FFFFFF"/>'
    panneau(2, 892, 168, f'<circle r="36" fill="#1A56C4" stroke="#FFFFFF" stroke-width="5"/>{fleche}', frac[5] - .04)
    vert = s1 + attente - .15
    css.append(f".fr{{fill-opacity:.2;animation:fr {C}s infinite step-end}}@keyframes fr{{0%{{fill-opacity:1}}{pct(vert, C)}{{fill-opacity:.2}}{pct(10.5, C)},100%{{fill-opacity:1}}}}"
               f".fv{{animation:fv {C}s infinite step-end}}@keyframes fv{{0%{{fill-opacity:.2}}{pct(vert, C)}{{fill-opacity:1}}{pct(10.5, C)},100%{{fill-opacity:.2}}}}"
               f".ha{{fill-opacity:0;transform-box:fill-box;transform-origin:center;animation:ha {C}s infinite}}@keyframes ha{{0%,{pct(vert, C)}{{transform:scale(.6);fill-opacity:.7}}{pct(vert + .9, C)},100%{{transform:scale(3);fill-opacity:0}}}}@keyframes hh{{to{{opacity:1}}}}")
    # la lumière verte ne se diffuse qu'au changement de feu : masquée avant
    css.append(f".hb{{animation:hb {C}s infinite step-end}}@keyframes hb{{0%{{opacity:0}}{pct(vert, C)}{{opacity:1}}{pct(vert + 1, C)},100%{{opacity:0}}}}.pn{{transform-origin:0 0}}")
    lampe = f"""<g transform="translate(884 404)"><rect x="-27" y="-66" width="54" height="132" rx="16" fill="#14181F" stroke="#FFFFFF" stroke-width="4"/>
  <circle class="fr" cy="-38" r="16" fill="#FF4A4A"/><circle r="16" fill="#F5C400" fill-opacity=".2"/><circle class="fv" cy="38" r="16" fill="#3BE28A"/>
  <g class="hb rm"><circle class="ha" cy="38" r="20" fill="#3BE28A"/></g></g>"""
    x, y = pts[0]
    body = f"""<path d="{rues}" fill="none" stroke="#FFFFFF" stroke-opacity=".13" stroke-width="16" stroke-linejoin="round"/>
<path class="tr" pathLength="100" d="{chemin}" fill="none" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="{x}" cy="{y}" r="24" fill="{d['vif']}" stroke="#FFFFFF" stroke-width="6"/><circle cx="{x}" cy="{y}" r="7" fill="{d['sur']}"/>
{''.join(panneaux)}{lampe}
<g class="rm"><circle r="15" fill="{d['sur']}" stroke="{d['vif']}" stroke-width="7"/><animateMotion dur="{C}s" repeatCount="indefinite" calcMode="linear" keyTimes="{lst(tk)}" keyPoints="{lst(kp)}" path="{chemin}"/></g>"""
    return "", "".join(css), body


SCENES = {"batipro": scene_batipro, "mywattup": scene_mywattup, "postpilot": scene_postpilot, "passeauvert": scene_passeauvert}


def projet(key):
    d = PROJETS[key]
    W, H = 1200, 600
    sdefs, scss, scene = SCENES[key](d)
    # téléphone : la vraie page d'accueil, qui défile
    px, py, pw_, ph_ = 938, 66, 222, 468
    img, ih = image_brute(os.path.join(OUT, "captures", f"{key}-mobile.jpg"), pw_ - 16)
    course = max(ih - (ph_ - 16), 0)
    defs = f"""{sdefs}<clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<clipPath id="ecran"><rect x="{px + 8}" y="{py + 8}" width="{pw_ - 16}" height="{ph_ - 16}" rx="26"/></clipPath>"""
    tel = f"""<rect x="{px}" y="{py}" width="{pw_}" height="{ph_}" rx="34" fill="#0B0E16" stroke="#FFFFFF" stroke-opacity=".22" stroke-width="2"/>
<g clip-path="url(#ecran)"><image class="df" x="{px + 8}" y="{py + 8}" width="{pw_ - 16}" height="{ih:.0f}" preserveAspectRatio="xMidYMin slice" xlink:href="{img}"/></g>"""
    taille = min(92, 452 / largeur(d["nom"], 1))
    pitch = "".join(t(64, 322 + i * 42, s, 32, d["doux"]) for i, s in enumerate(d["pitch"]))
    bouton = tr("Ouvrir le site")
    bw = largeur(bouton, 27) + 96
    texte = f"""{t(64, 92, d['secteur'], 28, d['doux'])}
{t(60, 258, d['nom'], f"{taille:.0f}", d['encre'], 800, extra=' letter-spacing="-2"')}
{pitch}
<rect x="64" y="470" width="{bw:.0f}" height="64" rx="32" fill="{d['vif']}"/>
{t(92, 511, "Ouvrir le site", 27, d['sur'], 800)}
<g class="fl"><path d="M{64 + bw - 50:.0f} 502h22m-9-9 9 9-9 9" fill="none" stroke="{d['sur']}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>"""
    style = f"""{scss}.df{{animation:df 18s cubic-bezier(.6,0,.3,1) infinite}}
@keyframes df{{0%,14%{{transform:none}}34%,48%{{transform:translateY({-course * .5:.0f}px)}}68%,84%{{transform:translateY({-course:.0f}px)}}100%{{transform:none}}}}
.fl{{animation:fl 2.6s cubic-bezier(.4,0,.2,1) infinite}}@keyframes fl{{0%,55%,100%{{transform:none}}75%{{transform:translateX(7px)}}}}"""
    body = f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="{d["fond"]}"/>{scene}</g>{tel}{texte}'
    return svg(W, H, f"{d['nom']} : {' '.join(tr(x) for x in d['pitch'])}", body, style, defs)


# ────────────────────────────────────────────────────── ce qu'il y a dessous ──
OUTILS = [("batipro", ["React, TypeScript", "Supabase", "Vercel", "Stripe", ""]),
          ("mywattup", ["JavaScript, PWA", "Supabase", "Vercel", "Whop", "Groq"]),
          ("postpilot", ["Node.js, PWA", "Supabase", "Railway", "Whop", "Groq"]),
          ("passeauvert", ["Next.js, React", "Supabase", "Vercel", "Whop", "Groq"])]


def archi(mode):
    p = PAL[mode]
    W, H, C = 1200, 540, 12
    defs, bg = card_bg(p, W, H)
    cols, y0, rh = [342, 588, 748, 922, 1064], 96, 88
    tetes = "".join(t(x, 64, s, 24, p["muted"]) for x, s in zip(cols, ["Code", "Données", "Hébergement", "Paiement", "IA"]))
    rangs = []
    for i, (cle, vals) in enumerate(OUTILS):
        d, y = PROJETS[cle], y0 + i * rh
        cells = "".join(t(x, y + 54, v, 27, p["text"], 600) if v else
                        f'<rect x="{x}" y="{y + 43}" width="22" height="3" rx="1.5" fill="{p["faint"]}"/>' for x, v in zip(cols, vals))
        rangs.append(f'<g class="up" style="animation-delay:{.1 + i * .1:.1f}s"><rect x="40" y="{y}" width="{W - 80}" height="1" fill="{p["line"]}"/>'
                     f'<rect x="40" y="{y + 27}" width="34" height="34" rx="9" fill="{d.get("puce", d["fond"])}" stroke="{p["line"]}"/>{t(92, y + 55, d["nom"], 32, p["text"], 800)}{cells}</g>')
    pas = "".join(f"{25 * i}%,{25 * i + 18}%{{transform:translateY({(i % 4) * rh}px)}}" for i in range(4)) + "100%{transform:none}"
    style = BASE_CSS + f".ra{{animation:ra {C}s cubic-bezier(.6,0,.15,1) infinite}}@keyframes ra{{{pas}}}"
    body = f"""{bg}<rect class="ra" x="20" y="{y0 + 5}" width="{W - 40}" height="{rh - 9}" rx="18" fill="{p['orange']}" fill-opacity=".17"/>
{tetes}{''.join(rangs)}
<rect x="40" y="{y0 + 4 * rh}" width="{W - 80}" height="1" fill="{p['line']}"/>
<g class="up" style="animation-delay:.6s">{t(40, H - 34, "Même méthode partout : chaque modification poussée sur GitHub part en ligne toute seule.", 26, p['muted'])}</g>"""
    return svg(W, H, "Les outils de chaque SaaS. Bâtipro : React, TypeScript, Supabase, Vercel, Stripe. MyWattUp : JavaScript, Supabase, Vercel, Whop, Groq. "
                     "PostPilot : Node.js, Supabase, Railway, Whop, Groq. Passe au Vert : Next.js, React, Supabase, Vercel, Whop, Groq.", body, style, defs)


# ─────────────────────────────────────────────────────────────────── parcours ──
def parcours(mode):
    p = PAL[mode]
    W, H, C = 1200, 500, 13.0
    defs, bg = card_bg(p, W, H)
    etapes = [("2024 à 2026", "Apprenti peintre", "en alternance, sur chantier", None), ("2026", "CAP Peinture", "obtenu avec mention", None),
              ("Juillet 2026", "Bâtipro", "mon premier SaaS en ligne", "batipro"), ("Septembre 2026", "MyWattUp", "sommeil, sport, nutrition", "mywattup"),
              ("Décembre 2026", "PostPilot", "la publication automatique", "postpilot"), ("Décembre 2026", "Passe au Vert", "la préparation au permis", "passeauvert")]
    corps, css, passe = [], [], 2.4
    for r in range(2):
        y, s = 72 + r * 220, .3 + r * (passe + .1)
        corps.append(f'<rect x="48" y="{y - 5}" width="{W - 96}" height="10" rx="5" fill="{p["line"]}"/>'
                     f'<g clip-path="url(#r{r})"><rect x="48" y="{y - 5}" width="{W - 96}" height="10" rx="5" fill="{p["orange"]}"/></g>')
        defs += f'<clipPath id="r{r}"><rect class="r r{r}" x="48" y="{y - 10}" width="{W - 96}" height="20"/></clipPath>'
        css.append(f".r{r}{{animation:r{r} {C}s infinite}}@keyframes r{r}{{0%,{pct(s, C)}{{transform:scaleX(0);animation-timing-function:linear}}{pct(s + passe, C)},{pct(12.2, C)}{{transform:none;animation-timing-function:ease-in}}{pct(12.9, C)},100%{{transform:scaleX(0)}}}}")
        for c in range(3):
            i = r * 3 + c
            date, nom, sous, cle = etapes[i]
            x, m = 48 + c * 376, s + passe * c / 2.94
            fond = PROJETS[cle].get("puce", PROJETS[cle]["fond"]) if cle else p["orange"]
            corps.append(f'<g class="m m{i}"><rect x="{x}" y="{y - 19}" width="38" height="38" rx="11" fill="{fond}" stroke="{p["bg"]}" stroke-width="6"/></g>'
                         f'<g class="up" style="animation-delay:{.15 + i * .08:.2f}s">{t(x, y + 60, date, 24, p["muted"])}{t(x, y + 104, nom, 38, p["text"], 800)}{t(x, y + 140, sous, 25, p["muted"])}</g>')
            css.append(f".m{i}{{animation:m{i} {C}s infinite}}@keyframes m{i}{{0%,{pct(m, C)}{{transform:scale(.5);animation-timing-function:cubic-bezier(.3,1.8,.5,1)}}{pct(m + .5, C)},{pct(12.2, C)}{{transform:none}}{pct(12.9, C)},100%{{transform:scale(.5)}}}}")
    style = BASE_CSS + "".join(css) + ".r{transform-box:fill-box;transform-origin:left}.m{transform-box:fill-box;transform-origin:center}"
    return svg(W, H, "Parcours : apprenti peintre en alternance de 2024 à 2026, CAP Peinture obtenu avec mention en 2026, Bâtipro en ligne en juillet 2026, "
                     "MyWattUp en septembre 2026, PostPilot et Passe au Vert en décembre 2026.", bg + "".join(corps), style, defs)


# ─────────────────────────────────────────────────────────────────── pied ──
def pied(mode):
    p = PAL[mode]
    W, H, C = 1200, 300, 13.0
    defs, bg = card_bg(p, W, H)
    cdefs, css, peinture, cache, rouleau = couche(p, W, H, 2, C, .4, 1.0, 12.0)
    phrase = "".join(t(58, 138 + i * 78, s, 76, p["bg"], 800, extra=' letter-spacing="-1.6"') for i, s in enumerate(["Préparer le support,", "soigner la finition."]))
    body = f'{bg}{peinture}<g clip-path="url(#couche)">{phrase}</g>{cache}{rouleau}'
    return svg(W, H, "Préparer le support, soigner la finition : au chantier comme dans le code.", body, css, defs + cdefs)


# ──────────────────────────────────────────────────────── avatar animé ──
def avatar(mode):
    """Avatar rond : un « O » peint au rouleau, en boucle, anneau qui tourne."""
    p = PAL[mode]
    S, c, R = 400, 200, 118
    circ = 2 * 3.14159 * R
    drips = [(-38, 34), (-6, 52), (30, 26)]
    coul = "".join(
        f'<path class="drip" style="animation-delay:{1.2 + i * 0.25:.2f}s" d="M{c + dx - 7} {c + R - 8}h14v{h - 7}a7 7 0 0 1-14 0z" fill="{p["orange"]}"/>'
        for i, (dx, h) in enumerate(drips))
    defs = f"""
  <clipPath id="rond"><circle cx="{c}" cy="{c}" r="196"/></clipPath>
  <pattern id="g" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="{p['grid']}"/></pattern>
  <radialGradient id="gl" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="{p['orange']}" stop-opacity="{p['glow']}"/><stop offset="1" stop-color="{p['orange']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="an" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{p['orange']}"/><stop offset=".5" stop-color="{p['blue']}"/><stop offset="1" stop-color="{p['orange']}" stop-opacity="0"/></linearGradient>"""
    body = f"""
<g clip-path="url(#rond)"><rect width="{S}" height="{S}" fill="{p['bg']}"/><rect width="{S}" height="{S}" fill="url(#g)"/><rect width="{S}" height="{S}" fill="url(#gl)"/>
  <g class="rm">{coul}</g>
  <circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="{p['panel2']}" stroke-width="54"/>
  <circle class="peint" cx="{c}" cy="{c}" r="{R}" fill="none" stroke="{p['orange']}" stroke-width="54" stroke-linecap="round"
    stroke-dasharray="{circ:.1f}" transform="rotate(-90 {c} {c})"/>
  <g class="roul rm"><g transform="translate({c} {c - R})">
    <path d="M0 -36V-58H34V-74" fill="none" stroke="{p['muted']}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="26" y="-96" width="16" height="26" rx="6" fill="{p['faint']}"/>
    <rect x="-16" y="-36" width="32" height="72" rx="11" fill="{p['text']}"/><rect x="-16" y="-36" width="32" height="72" rx="11" fill="{p['orange']}" fill-opacity=".45"/>
    <path d="M-8 -28V28M0 -28V28M8 -28V28" stroke="{p['orange']}" stroke-opacity=".5" stroke-width="2"/></g></g>
  {t(c, c + 12, "</>", 40, p['text'], 800, MONO, "middle")}
</g>
<circle class="anneau" cx="{c}" cy="{c}" r="193" fill="none" stroke="url(#an)" stroke-width="6"/>
<circle cx="{c}" cy="{c}" r="196" fill="none" stroke="{p['line']}" stroke-width="2"/>"""
    style = f"""
.peint{{animation:peint 8s cubic-bezier(.6,0,.3,1) infinite}}
@keyframes peint{{0%,6%{{stroke-dashoffset:{circ:.1f}}}55%,90%{{stroke-dashoffset:0;opacity:1}}97%{{opacity:0;stroke-dashoffset:0}}100%{{opacity:0;stroke-dashoffset:{circ:.1f}}}}}
.roul{{transform-origin:{c}px {c}px;animation:roul 8s cubic-bezier(.6,0,.3,1) infinite}}
@keyframes roul{{0%,6%{{transform:rotate(0);opacity:1}}55%{{transform:rotate(360deg);opacity:1}}62%,100%{{transform:rotate(360deg);opacity:0}}}}
.anneau{{transform-origin:{c}px {c}px;animation:tour 6s linear infinite}}@keyframes tour{{to{{transform:rotate(360deg)}}}}
.drip{{transform-box:fill-box;transform-origin:top;animation:drip 8s infinite}}
@keyframes drip{{0%,55%{{transform:scaleY(0)}}75%,90%{{transform:scaleY(1);opacity:1}}97%,100%{{transform:scaleY(1);opacity:0}}}}"""
    return svg(S, S, "Avatar animé d'Osman : un O peint au rouleau autour du symbole du code.", body, style, defs)


# ─────────────────────────────────────────────────── pastilles de thème ──
def pastille(tid, info):
    """Bouton de thème pour le README : aperçu des couleurs + nom."""
    p = PAL["dark"]
    W, H = 260, 92
    dots = "".join(f'<circle cx="{30 + i * 26}" cy="62" r="9" fill="{p[k]}"/>' for i, k in enumerate(["orange", "blue", "green", "text"]))
    body = f"""<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{p['bg']}" stroke="{p['line']}" stroke-width="2"/>
{t(22, 38, info['nom'], 22, p['text'], 800)}{dots}
<g class="pulse">{t(W - 22, 68, "choisir →", 15, p['orange'], 700, SANS, "end")}</g>"""
    return svg(W, H, f"Thème {info['nom']}", body, BASE_CSS)


def pastille_auto(cfg):
    """Bouton « Auto » : le thème suit l'heure et la saison (4 saisons en dégradé)."""
    p = PAL["dark"]
    W, H = 260, 92
    cols = [cfg["themes"][k]["dark"].get("orange", p["orange"]) for k in ("sakura", "ocean", "foret", "nord")]
    stops = "".join(f'<stop offset="{i / 3:.2f}" stop-color="{c}"/>' for i, c in enumerate(cols))
    body = f"""<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{p['bg']}" stroke="url(#sa)" stroke-width="2.5"/>
{t(22, 38, "Auto", 22, p['text'], 800)}{t(84, 38, "heure + saison", 14, p['muted'], 400, SANS)}
<rect x="22" y="54" width="104" height="16" rx="8" fill="url(#sa)" class="tourne"/>
<g class="pulse">{t(W - 22, 68, "choisir →", 15, p['orange'], 700, SANS, "end")}</g>"""
    defs = f'<linearGradient id="sa" x1="0" x2="1">{stops}</linearGradient>'
    style = BASE_CSS + ".tourne{animation:pulse 3s ease-in-out infinite}"
    return svg(W, H, "Thème automatique : suit l'heure et la saison", body, style, defs)


REACTIONS = [("feu", "🔥", "Ça claque"), ("bravo", "👏", "Bravo"), ("wow", "🤯", "Impressionnant"),
             ("idee", "💡", "Inspirant"), ("peinture", "🎨", "Beau boulot")]


def bouton_reaction(rid, emoji, nom, mode="dark"):
    """Bouton cliquable du README : un emoji qui sautille, comme un pot de peinture."""
    p = PAL[mode]
    W, H = 132, 132
    body = f"""<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="30" fill="{p['panel']}" stroke="{p['line']}" stroke-width="2"/>
<g transform="translate(66 74)"><g class="hop"><text font-family="'Apple Color Emoji', 'Segoe UI Emoji', 'Noto Color Emoji', sans-serif" font-size="52" text-anchor="middle">{emoji}</text></g></g>
{t(66, 112, nom, 14, p['muted'], 700, SANS, "middle")}"""
    style = BASE_CSS + """.hop{animation:hop 3s cubic-bezier(.3,1.6,.5,1) infinite}
@keyframes hop{0%,75%,100%{transform:none}82%{transform:translateY(-8px) rotate(-8deg) scale(1.12)}90%{transform:rotate(5deg)}}"""
    return svg(W, H, (f"React: {tr(nom)}" if LANG == "en" else f"Réagir : {nom}"), body, style)


# ───────────────────────────────── variantes par thème (servies par serveur/) ──
THEMES_JSON = os.path.join(ROOT, "serveur", "lib", "themes.json")
THEMES_OUT = os.path.join(ROOT, "serveur", "themes")


def ecrit_themes(titres):
    """Toutes les images, pour chaque thème : le serveur redirige vers le thème choisi."""
    import copy
    with open(THEMES_JSON, encoding="utf-8") as f:
        cfg = json.load(f)
    base = copy.deepcopy(PAL)
    n = 0
    for tid in cfg["ordre"]:
        info = cfg["themes"][tid]
        # Les variantes de palette réutilisent le SVG Chantier, recoloré par /img.
        if info.get("gabarit"):
            continue
        for mode in base:
            PAL[mode] = {**base[mode], **{k: v for k, v in info[mode].items() if k in base[mode]}}
        global LANG, GABARIT
        GABARIT = True
        for lang in ("fr", "en"):
            LANG = lang
            dossier = os.path.join(THEMES_OUT, tid) + ("/en" if lang == "en" else "")
            os.makedirs(dossier, exist_ok=True)
            files = {}
            for mode in base:
                files[f"hero-{mode}.svg"] = hero(mode)
                for num, title in titres:
                    files[f"titre-{num}-{mode}.svg"] = titre(mode, title)
                for cle in PROJETS:
                    files[f"projet-{cle}-{mode}.svg"] = projet(cle)
                files[f"archi-{mode}.svg"] = archi(mode)
                files[f"parcours-{mode}.svg"] = parcours(mode)
                files[f"pied-{mode}.svg"] = pied(mode)
                for rid, emoji, nom in REACTIONS:
                    files[f"reaction-{rid}-{mode}.svg"] = bouton_reaction(rid, emoji, nom, mode)
            for name, content in files.items():
                with open(os.path.join(dossier, name), "w", encoding="utf-8") as f:
                    f.write(content)
            n += len(files)
        LANG, GABARIT = "fr", False
        for vieux in glob.glob(os.path.join(THEMES_OUT, tid, "avatar-*.svg")):
            os.remove(vieux)
        with open(os.path.join(OUT, f"theme-{tid}.svg"), "w", encoding="utf-8") as f:
            f.write(pastille(tid, info))
    for mode in base:
        PAL[mode] = base[mode]
    with open(os.path.join(OUT, "theme-auto.svg"), "w", encoding="utf-8") as f:
        f.write(pastille_auto(cfg))
    # captures servies à part : le serveur les insère dans les cartes projet (pas de copie par thème)
    cap = os.path.join(THEMES_OUT, "captures")
    os.makedirs(cap, exist_ok=True)
    for src in glob.glob(os.path.join(OUT, "captures", "*.jpg")):
        shutil.copyfile(src, os.path.join(cap, os.path.basename(src)))
    print(f"{n} images de thème écrites dans {THEMES_OUT}")


def main():
    os.makedirs(OUT, exist_ok=True)
    titres = [("01", "Quatre SaaS en ligne"), ("02", "Comment je construis"), ("03", "D'où je viens"),
              ("04", "Activité"), ("05", "Laisse ta trace"), ("06", "On en parle ?")]
    files = {}
    for mode in PAL:
        files[f"hero-{mode}.svg"] = hero(mode)
        for num, title in titres:
            files[f"titre-{num}-{mode}.svg"] = titre(mode, title)
        for cle in PROJETS:
            files[f"projet-{cle}-{mode}.svg"] = projet(cle)
        files[f"archi-{mode}.svg"] = archi(mode)
        files[f"parcours-{mode}.svg"] = parcours(mode)
        files[f"pied-{mode}.svg"] = pied(mode)
        files[f"avatar-{mode}.svg"] = avatar(mode)
    for rid, emoji, nom in REACTIONS:
        files[f"reaction-{rid}.svg"] = bouton_reaction(rid, emoji, nom)
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
    ecrit_themes(titres)
    from mur import ecrit_pots
    ecrit_pots(OUT)
    print(f"{len(files)} fichiers écrits dans {OUT} (+ pots de peinture)")


if __name__ == "__main__":
    main()

