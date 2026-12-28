"""Écrit README.en.md (version anglaise du profil) à partir de README.md.

Les images servies par Vercel reçoivent &lang=en (textes dessinés en anglais) ; les textes
du README sont traduits ci-dessous. Relancer après chaque modification de README.md :
    python3 .github/scripts/readme_en.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TEXTES = [
    ('Fresque collective animée : 144 cases, une seule image. Ouvre la fresque pour choisir une case et la peindre.',
     'Animated community mural: 144 squares in one image. Open the mural to choose a square and paint it.'),
    ('>Aurore boréale</a>', '>Northern Lights</a>'),
    ('>Volcan</a>', '>Volcano</a>'),
    ('>Abysses</a>', '>Abyss</a>'),
    ('>Glacier</a>', '>Glacier</a>'),
    ('>Désert</a>', '>Desert</a>'),
    ('>Terracotta</a>', '>Terracotta</a>'),
    ('>Cuivre</a>', '>Copper</a>'),
    ('>Cobalt</a>', '>Cobalt</a>'),
    ('>Émeraude</a>', '>Emerald</a>'),
    ('>Rubis</a>', '>Ruby</a>'),
    ('>Améthyste</a>', '>Amethyst</a>'),
    ('>Menthe</a>', '>Mint</a>'),
    ('>Citron</a>', '>Lemon</a>'),
    ('>Café crème</a>', '>Cream Coffee</a>'),
    ('>Papier & encre</a>', '>Paper & Ink</a>'),
    ('>Graphite</a>', '>Graphite</a>'),
    ('>Arcade rétro</a>', '>Retro Arcade</a>'),
    ('>Synthwave</a>', '>Synthwave</a>'),
    ('>Rose poudré</a>', '>Powder Pink</a>'),
    ('>Lagon</a>', '>Lagoon</a>'),
    ('>Prune</a>', '>Plum</a>'),
    ('>Cosmos</a>', '>Cosmos</a>'),
    ('>Ardoise</a>', '>Slate</a>'),
    ('>Contraste net</a>', '>High Contrast</a>'),

    ('24 nouveaux univers · activation pour tous les visiteurs', '24 new worlds · applies to all visitors'),


    ('<p align="center"><b>Français</b> · <a href="https://github.com/mmr45/mmr45/blob/main/README.en.md">English</a></p>',
     '<p align="center"><a href="https://github.com/mmr45">Version française</a> · <b>English</b></p>'),
    ('Osman, peintre en bâtiment et développeur. Quatre SaaS en ligne : Bâtipro, MyWattUp, PostPilot et Passe au Vert.',
     'Osman, house painter and developer. Four live SaaS products: Bâtipro, MyWattUp, PostPilot and Passe au Vert.'),
    ('Terminal en direct : heure de Paris et ping réel des quatre SaaS à chaque affichage',
     'Live terminal: Paris time and a real ping of the four SaaS on every view'),
    ("Visites du profil en direct : ton numéro de visite, les 30 derniers jours et les dernières visites. Clique pour le tableau de bord complet.",
     "Live profile visits: your visitor number, the last 30 days and the latest visits. Click for the full dashboard."),
    ("Thème actuel du profil.", "Current profile theme."),
    ('Changer les couleurs du profil (36 thèmes)',
     'Change the profile colours (36 themes)'),
    ("Thème automatique : suit l'heure et la saison", "Automatic theme: follows the time and season"),
    ('alt="Thème ', 'alt="Theme '),
    ('Theme Néon"', 'Theme Neon"'), ('Theme Océan"', 'Theme Ocean"'), ('Theme Forêt"', 'Theme Forest"'),
    ('Theme Coucher de soleil"', 'Theme Sunset"'), ('Theme Or &amp; noir"', 'Theme Gold &amp; black"'), ('Theme Lavande"', 'Theme Lavender"'),
    ("Un clic change les couleurs de tout le profil, pour tout le monde. « Auto » suit l'heure et la saison : printemps sakura, été océan, automne forêt, hiver nord, coucher de soleil le soir et néon la nuit. Recharge la page pour voir le résultat.",
     "One click changes the colours of the whole profile, for everyone. “Auto” follows the time and season: sakura in spring, ocean in summer, forest in autumn, nord in winter, sunset in the evening and neon at night. Reload the page to see the result."),
    ('Quatre SaaS en ligne"',
     'Four live SaaS products"'),
    ('Bâtipro : créer son entreprise du bâtiment sans se noyer dans la paperasse. Test de qualification, statut juridique, dossier INPI, devis en PDF.',
     'Bâtipro: start a construction business without drowning in paperwork. Eligibility test, legal status, company filing, quotes as PDF.'),
    ("MyWattUp : le coach qui croise sommeil, sport et alimentation. Score d'énergie, repas adaptés, scanner de produits.",
     'MyWattUp: the coach that blends sleep, training and food. Energy score, tailored meals, product scanner.'),
    ("En direct : disponibilité et temps de réponse des quatre SaaS, avec l'heure de Paris",
     'Live: uptime and response time of the four SaaS, with the Paris time'),
    ('PostPilot : Dépose tes vidéos, elles se publient seules toute la semaine.',
     'PostPilot: drop your videos, they post themselves all week long.'),
    ("Passe au Vert : S'entraîner autour de son centre d'examen, avant le jour J.",
     'Passe au Vert: practise around your driving test centre, before the big day.'),
    ('Voir aussi : mur de code, succès, feuille de route, terminal en direct',
     'More: code wall, achievements, roadmap, live terminal'),
    ("Comment je construis", "How I build"),
    ('Les outils de chaque SaaS. Bâtipro : React, TypeScript, Supabase, Vercel, Stripe. MyWattUp : JavaScript, Supabase, Vercel, Whop, Groq. PostPilot : Node.js, Supabase, Railway, Whop, Groq. Passe au Vert : Next.js, React, Supabase, Vercel, Whop, Groq.',
     'The tools behind each SaaS. Bâtipro: React, TypeScript, Supabase, Vercel, Stripe. MyWattUp: JavaScript, Supabase, Vercel, Whop, Groq. PostPilot: Node.js, Supabase, Railway, Whop, Groq. Passe au Vert: Next.js, React, Supabase, Vercel, Whop, Groq.'),
    ("D'où je viens", "Where I come from"),
    ('Parcours : apprenti peintre en alternance de 2024 à 2026, CAP Peinture avec mention en 2026, Bâtipro en ligne en juillet 2026, MyWattUp en septembre 2026, PostPilot et Passe au Vert en décembre 2026.',
     'Path: apprentice painter in work-study from 2024 to 2026, painting diploma with honours in 2026, Bâtipro live in July 2026, MyWattUp in September 2026, PostPilot and Passe au Vert in December 2026.'),
    ('alt="Activité"', 'alt="Activity"'),
    ("Mes stats GitHub sur 12 mois : contributions, commits, pull requests, jours actifs, série de jours et langages, aux couleurs du thème",
     "My GitHub stats over 12 months: contributions, commits, pull requests, active days, streak and languages, in the theme's colours"),
    ("Feuille de route : mes dernières livraisons sur Bâtipro et MyWattUp, et ce qui est en cours, relevées chaque nuit",
     "Roadmap: my latest releases on Bâtipro and MyWattUp, and what is in progress, collected every night"),
    ("Succès débloqués : ils s'allument tout seuls quand je passe un cap (commits, contributions, visites, coups de pinceau…)",
     "Achievements: they light up on their own when I reach a milestone (commits, contributions, visits, brush strokes…)"),
    ('<b>La fresque : ouvre le mur, choisis une case et ta couleur.</b> Ou clique un pot pour peindre la prochaine case libre. Pas de compte ; le mur est partagé entre tous les visiteurs.', '<b>The mural: open the wall, choose a square and your colour.</b> Or click a paint can to paint the next empty square. No account; everyone shares the wall.'),
    ("Mon mur de code : un rouleau de peinture repeint mes contributions des 12 derniers mois, une case par jour",
     "My code wall: a paint roller repaints my contributions of the last 12 months, one square per day"),
    ("Mes contributions des 12 derniers mois en ville 3D animée : une tour par jour, plus elle est haute, plus j'ai codé",
     "My contributions over the last 12 months as an animated 3D city: one tower per day, the taller it is, the more I coded"),
    ("Laisse ta trace", "Leave your mark"),
    ("Réactions des visiteurs au profil, comptées en direct", "Visitor reactions to the profile, counted live"),
    ("Réagir : Ça claque", "React: Fire"), ("Réagir : Bravo", "React: Bravo"), ("Réagir : Impressionnant", "React: Mind-blown"),
    ("Réagir : Inspirant", "React: Inspiring"), ("Réagir : Beau boulot", "React: Nice work"),
    ("On en parle ?", "Let's talk?"),
    ("Un retour sur un projet, une question sur le bâtiment ou sur le code : écris-moi, je réponds.",
     "Feedback on a project, a question about building work or code: write to me, I reply."),
    ('Préparer le support, soigner la finition : au chantier comme dans le code.',
     'Prep the surface, perfect the finish: on site as in code.'),
]
COULEURS = {"orange": "orange", "bleu": "blue", "vert": "green", "jaune": "yellow", "rose": "pink", "violet": "purple", "blanc": "white"}


def main():
    s = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    for fr, en in TEXTES:
        if fr not in s:
            print(f"! texte absent de README.md : {fr[:60]}")
        s = s.replace(fr, en)
    s = re.sub(r'alt="Peindre en (\w+)"', lambda m: f'alt="Paint it {COULEURS.get(m.group(1), m.group(1))}"', s)
    # images dessinées par le serveur : version anglaise
    s = re.sub(r'(https://mmr45-profil\.vercel\.app/(?:img/[\w-]+\.svg|terminal\.svg|vues\.svg|live\.svg|reactions\.svg|mur\.svg|theme-actuel\.svg)\?[^"]*)"',
               lambda m: m.group(1) + '&amp;lang=en"', s)
    s = re.sub(r'(https://mmr45-profil\.vercel\.app/theme-actuel\.svg)"', r'\1?lang=en"', s)
    restes = re.findall(r"[àâçéèêëîïôûùœ]\w*", re.sub(r"Bâtipro|Version française", "", s))
    if restes:
        print("! mots français restants :", sorted(set(restes))[:20])
    open(os.path.join(ROOT, "README.en.md"), "w", encoding="utf-8").write(s)
    print("README.en.md écrit")


if __name__ == "__main__":
    main()

