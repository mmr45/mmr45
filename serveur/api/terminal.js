// GET /terminal.svg?theme=dark|light : heure de Paris et ping réel des quatre SaaS, à chaque affichage.
import { themeActuel } from '../lib/theme.js';
import { avecLangue } from '../lib/langue.js';
import { renderTerminal } from '../lib/rendu.js';

import { SITES } from '../lib/live.js';
import { NOMS_SAAS } from '../lib/cartes.js';

async function ping([cle, url]) {
  const nom = NOMS_SAAS[cle];
  const t0 = performance.now();
  try {
    const r = await fetch(url, { signal: AbortSignal.timeout(5000), headers: { 'User-Agent': 'mmr45-profil-terminal' } });
    await r.arrayBuffer();
    return { nom, ok: r.status >= 200 && r.status < 400, ms: Math.round(performance.now() - t0) };
  } catch {
    return { nom, ok: false, ms: 0 };
  }
}

function salut(h, en) {
  if (en) {
    if (h < 6) return 'echo "It\'s late. I\'m probably still coding."';
    if (h < 12) return 'echo "Morning! Coffee, job site, then code."';
    if (h < 18) return 'echo "Good afternoon, thanks for stopping by!"';
    return 'echo "Good evening! Enjoy the profile."';
  }
  if (h < 6) return "echo \"Il est tard. Moi, je code sûrement encore.\"";
  if (h < 12) return 'echo "Bonjour ! Café, chantier, puis code."';
  if (h < 18) return 'echo "Bon après-midi, merci de passer !"';
  return 'echo "Bonsoir ! Bonne visite sur mon profil."';
}

export default async function handler(req, res) {
  const now = new Date();
  const sites = await Promise.all(Object.entries(SITES).map(ping));
  const date = new Intl.DateTimeFormat(req.query.lang === 'en' ? 'en-GB' : 'fr-FR', { timeZone: 'Europe/Paris', weekday: 'long', day: '2-digit', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit', second: '2-digit' }).format(now);
  const h = Number(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Paris', hour: 'numeric', hourCycle: 'h23' }).formatToParts(now).find((x) => x.type === 'hour').value);
  res.setHeader('Content-Type', 'image/svg+xml; charset=utf-8');
  res.setHeader('Cache-Control', 'no-cache, no-store, must-revalidate, max-age=0'); // camo de GitHub garde sinon une vieille couleur
  res.setHeader('Vercel-CDN-Cache-Control', 'max-age=20');
  const themeA = await themeActuel().catch(() => 'chantier');
  res.status(200).send(avecLangue(req.query.lang, () => renderTerminal({ date, sites, salut: salut(h, req.query.lang === 'en') }, req.query.theme === 'light' ? 'light' : 'dark', themeA)));
}
