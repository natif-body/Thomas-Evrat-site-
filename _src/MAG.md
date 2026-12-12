# Publication hebdomadaire d'un article du Mag — mode opératoire

Site : https://www.evrat-coach.fr (GitHub Pages, dépôt natif-body/Thomas-Evrat-site-).
Le site est **généré** par `_src/build.py` (ne jamais modifier les .html à la main).
GitHub Pages publie la branche `claude/remove-intervention-zone-QiOmL` ; `main` est la branche de travail.
Les dossiers commençant par `_` ne sont pas publiés (Jekyll les ignore).

## 1. Choisir le sujet
Ouvrir `_src/mag/SUJETS.md`, prendre le premier sujet non coché adapté à la saison. Vérifier dans `_src/mag/` et `_src/build.py` (ARTICLES) qu'aucun article existant ne vise déjà le même mot-clé principal (éviter la cannibalisation). Si la liste est épuisée, ajouter 4 à 6 nouveaux sujets distincts en fin de liste.

## 2. Écrire l'article (fichier `_src/mag/AAAA-MM-<slug>.json`)
```json
{"slug": "mot-cle-principal-court", "cat": "Sport santé", "min": 5, "date": "AAAA-MM-JJ",
 "title": "Titre ≤ 60 caractères avec le mot-clé principal",
 "desc": "Meta description 140–155 caractères, mot-clé + bénéfice + coach sportif à domicile.",
 "img": "illu-<slug>.jpg", "alt": "Illustration : …",
 "body": "<p>…</p><h2>…</h2><p>…</p>…"}
```
Catégories existantes : « Sport santé », « Posture & santé », « Perte de poids » (en créer une courte si besoin).

Règles de rédaction (voix de Thomas Evrat, coach sportif à domicile depuis 2017, BPJEPS, certifié Pilates, Brignais / sud-ouest lyonnais) :
- Français, vouvoiement, ton humain et concret, 800 à 1 200 mots, 4 à 6 sections `<h2>`, paragraphes courts, listes `<ul>` si utile.
- Le mot-clé principal dans le titre, le premier paragraphe et au moins un `<h2>` ; variantes naturelles, pas de bourrage.
- 2 à 4 liens internes en HTML relatif : `prestations.html`, `tarifs.html`, `contact.html` (bilan offert), un autre article du Mag, et si pertinent une page ville (ex. `coach-sportif-domicile-brignais.html`).
- Terminer par un paragraphe d'appel à l'action vers le bilan de forme gratuit (`contact.html`).
- **Ne rien inventer** : pas de statistiques chiffrées sans source, pas de faux témoignages, pas de nouveau client. Faits utilisables : coaching uniquement à domicile, bilan de forme gratuit de 30 min, forfait mensuel 280 €/mois (2 séances/semaine, soit 32 € la séance), séance individuelle 39 €, en couple 49 €, 50 % d'avance immédiate du crédit d'impôt (services à la personne), Pierre a perdu 16 kg (avis client réel).
- Sujet santé : ajouter une phrase en italique rappelant de consulter son médecin en cas de douleur, pathologie ou reprise après longue inactivité.
- Pas de « Natif Body » dans le Mag. Échapper les guillemets doubles dans le JSON.

## 3. Illustration (jamais de photo de Thomas dans le Mag)
Écrire un petit fragment SVG (1200×1200, formes simples dans la charte : fond sombre fourni, dégradé rouge `url(#g)`, gris #1f1d1b, texte #F4F0EA, polices `U` = Unbounded et `M` = Manrope, flou `url(#blur)`), laisser libre la zone du titre (y > 1000), puis :
```
pip install --break-system-packages playwright pillow fonttools >/dev/null 2>&1; python3 -m playwright install chromium >/dev/null 2>&1
python3 _src/illus/render.py illu-<slug> /tmp/art.svgpart "Mot du titre" "mot en rouge"
```
(Si Chromium est indisponible, le script fait un rendu Pillow de secours.) Vérifier l'image visuellement.

## 4. Générer et vérifier
```
python3 _src/build.py
```
Vérifier : la nouvelle page `<slug>.html` existe, apparaît en tête de `blog.html`, est dans `sitemap.xml`, aucun lien interne cassé, titre ≤ 60 et description ≤ 160 caractères.

## 5. Publier
Cocher le sujet dans `SUJETS.md`, puis :
```
git add -A && git commit -m "Le Mag : <titre>"
git push origin main
B=claude/remove-intervention-zone-QiOmL
git fetch origin "+refs/heads/$B:refs/remotes/origin/$B"
C=$(git commit-tree $(git rev-parse main^{tree}) -p origin/$B -p main -m "Publication Le Mag : <titre>")
git push origin $C:refs/heads/$B
```
Attendre ~2 min puis vérifier en ligne `https://www.evrat-coach.fr/<slug>.html` et `https://www.evrat-coach.fr/blog.html`.

## 6. Compte rendu
Envoyer à Thomas, en français, le titre, le lien de l'article et 2 lignes de résumé.
