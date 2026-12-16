import re
# -*- coding: utf-8 -*-
"""Génère le site Thomas Evrat — coach sportif à domicile (style Natif Body)."""
import json, os

SITE = "https://www.evrat-coach.fr"
CAL = "https://calendly.com/thomas-evrat-coach/30min"
TEL = "06 27 14 24 53"
TEL_HREF = "tel:+33627142453"
MAIL = "thomas@evrat-coach.fr"
SOCIAL = {
    "LinkedIn": "https://www.linkedin.com/in/thomas-evrat-b39113b1/",
    "Instagram": "https://www.instagram.com/natif_body/",
    "Facebook": "https://www.facebook.com/BodyNatif",
}
ZONES = ["Brignais", "Saint-Genis-Laval", "Chaponost", "Irigny", "Sainte-Foy-lès-Lyon",
         "Tassin-la-Demi-Lune", "Vourles", "Mornant", "Francheville", "Oullins",
         "Pierre-Bénite", "Vernaison", "Grigny", "Montagny", "Taluyers"]

# ---------- icônes (trait fin, style Natif) ----------
def ic(d, size=22):
    return (f'<svg class="ico" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>')

I = {
    "clip": '<rect x="5" y="4" width="14" height="17" rx="1"/><path d="M9 4V3h6v1M9 10h6M9 14h6M9 18h3"/>',
    "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".5"/>',
    "dumbbell": '<path d="M6 7v10M3 9v6M18 7v10M21 9v6M6 12h12"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M7 12h3l1-2 2 4 1-2h3"/>',
    "flame": '<path d="M12 21a6 6 0 0 0 6-6c0-4-3-6-4-10-2 2-3 4-3 6-1-1-2-2-2-4-2 2-3 5-3 8a6 6 0 0 0 6 6z"/>',
    "run": '<circle cx="14" cy="4.5" r="1.5"/><path d="M7 21l3-6 3 2v4M10 15l1-5 4 3h3M11 10L8 9l-2 3"/>',
    "lotus": '<path d="M12 20c-4 0-8-2-9-6 3 0 6 1 9 4 3-3 6-4 9-4-1 4-5 6-9 6z"/><path d="M12 18c-2-3-2-7 0-12 2 5 2 9 0 12z"/>',
    "posture": '<circle cx="12" cy="4" r="1.5"/><path d="M12 6v14M8 10h8M9 20l3-4 3 4"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "apple": '<path d="M12 7c-1-3-4-3-5-1-3 0-4 3-4 6 0 5 3 9 5 9 1.5 0 2-.7 4-.7s2.5.7 4 .7c2 0 5-4 5-9 0-3-1-6-4-6-1-2-4-2-5 1z"/><path d="M12 7c0-2 1-3 3-4"/>',
    "home": '<path d="M3 11l9-7 9 7M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "euro": '<path d="M17 6a7 7 0 1 0 0 12M4 10h9M4 14h9"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 6l9 7 9-7"/>',
    "pin": '<path d="M12 21s-7-6-7-12a7 7 0 0 1 14 0c0 6-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="1"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "check": '<path d="M5 12l5 5L20 7"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
SOC_SVG = {
    "LinkedIn": '<path d="M20.4 20.5h-3.5v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9v5.7H9.4V9h3.4v1.6c.5-.9 1.6-1.9 3.4-1.9 3.6 0 4.3 2.4 4.3 5.5v6.3zM5.3 7.4a2 2 0 1 1 0-4.1 2 2 0 0 1 0 4.1zm1.8 13.1H3.6V9h3.5v11.5z"/>',
    "Instagram": '<path d="M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 3.9 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2zm0 4.6a5.2 5.2 0 1 0 0 10.4 5.2 5.2 0 0 0 0-10.4zm0 8.5a3.3 3.3 0 1 1 0-6.6 3.3 3.3 0 0 1 0 6.6zm5.4-9.9a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/>',
    "Facebook": '<path d="M24 12.1C24 5.4 18.6 0 12 0S0 5.4 0 12.1c0 6 4.4 11 10.1 11.9v-8.4h-3v-3.5h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5c-1.5 0-2 .9-2 1.9v2.3h3.3l-.5 3.5h-2.8V24C19.6 23 24 18.1 24 12.1z"/>',
}

# ---------- contenu ----------
ETAPES = [
    ("clip", "Bilan Initial Complet", "Analyse morpho-anatomique, discussion approfondie et questionnaire détaillé pour identifier précisément vos besoins, vos objectifs et vos contraintes."),
    ("target", "Programme Personnalisé", "Création d'un programme d'entraînement 100% sur-mesure adapté à votre morphologie, votre niveau et vos objectifs spécifiques."),
    ("dumbbell", "Séances de Coaching", "Entraînements personnalisés à votre domicile avec un suivi rigoureux de votre progression et des ajustements réguliers du programme."),
    ("chart", "Suivi Sportif & Nutritionnel", "Accompagnement complet avec plan nutritionnel personnalisé, suivi de vos résultats et disponibilité par WhatsApp pour vos questions."),
]
PRESTA = [
    ("dumbbell", "Renforcement Musculaire", "renforcement-musculaire", "Développez votre force et sculptez votre silhouette avec des programmes de musculation adaptés. Utilisation de charges libres, haltères, TRX, gilets lestés et matériel varié pour un travail complet et efficace."),
    ("heart", "Sport Santé & Bien-être", "sport-sante", "<strong>Ma spécialité</strong> : reprenez une activité physique en douceur avec un accompagnement bienveillant. Amélioration de votre condition physique globale, réduction du stress et renforcement de votre système immunitaire."),
    ("flame", "Perte de Poids & Minceur", "perte-de-poids", "Atteignez vos objectifs avec un programme complet alliant entraînement cardiovasculaire, renforcement musculaire et plan nutritionnel personnalisé pour des résultats durables et sains."),
    ("run", "Préparation Physique", "preparation-physique", "Préparez-vous pour une compétition, un événement sportif ou un défi personnel avec des séances ciblées. Travail de l'explosivité, de l'endurance et de la résistance selon vos besoins spécifiques."),
    ("lotus", "Stretching, Pilates & Mobilité", "pilates-mobilite", "Améliorez votre souplesse, votre posture et renforcez vos muscles profonds. Techniques douces et efficaces pour prévenir les blessures et soulager les tensions du quotidien. Certifié Pilates."),
    ("posture", "Rééquilibrage Postural", "reequilibrage-postural", "Corrigez vos déséquilibres musculaires et posturaux suite à une blessure ou à de mauvaises habitudes. Travail proprioceptif et renforcement ciblé pour retrouver une posture optimale et réduire les douleurs."),
    ("bolt", "Cross Training & HIIT", "cross-training-hiit", "Séances haute intensité mêlant cardio, force et endurance. Idéal pour brûler un maximum de calories, améliorer vos performances et repousser vos limites dans une approche functional training."),
    ("apple", "Coaching Nutritionnel", "coaching-nutritionnel", "Accompagnement nutritionnel complet pour optimiser vos résultats. Plan alimentaire personnalisé, conseils adaptés à votre mode de vie et suivi régulier pour une transformation globale et durable."),
]
POURQUOI = [
    ("home", "Confort", "Entraînez-vous chez vous, sans perte de temps dans les transports"),
    ("user", "Personnalisé", "Programme 100% adapté à vos objectifs et votre niveau"),
    ("clock", "Flexible", "Horaires adaptés à votre emploi du temps"),
    ("euro", "Économique", "50% de réduction immédiate grâce à l'avance du crédit d'impôt"),
]
HIGHLIGHTS = ["Coach depuis 2017", "Diplômé BPJEPS", "Certifié Pilates", "Coaching à domicile",
              "Sport santé & bien-être", "Sud-Ouest Lyonnais"]
TARIFS = [
    dict(name="Séance Individuelle", old="78€", price="39€", unit="la séance", note="Prix direct avec avance immédiate", hot=False,
         items=["1 séance d'1h à votre domicile", "Programme personnalisé adapté", "Plan nutritionnel inclus",
                "Suivi WhatsApp personnalisé", "Matériel fourni et varié", "Tous niveaux acceptés",
                "Flexibilité des horaires", "Coaching bienveillant"]),
    dict(name="Forfait Mensuel", old="560€", price="280€", unit="par mois", note="8 à 10 séances par mois", hot=True,
         items=["8 à 10 séances/mois à domicile", "Engagement 6 mois minimum", "Suivi personnalisé régulier",
                "Plan nutritionnel complet", "Contact WhatsApp illimité", "Ajustements du programme",
                "Suivi de vos résultats chaque mois", "Matériel fourni et varié"]),
    dict(name="Séance en Couple", old="98€", price="49€", unit="la séance", note="Prix direct avec avance immédiate", hot=False,
         items=["1 séance d'1h pour 2 personnes", "Programmes adaptés à chacun", "Plan nutritionnel pour 2",
                "Suivi WhatsApp personnalisé", "Motivation partagée", "Matériel fourni et varié",
                "Économique et convivial", "Renforce la complicité"]),
]
FAQ = [
    ("Comment fonctionne l'avance immédiate du crédit d'impôt ?",
     "Grâce au service à la personne, vous bénéficiez de 50% de réduction immédiate. Vous êtes prélevé directement du prix final, sans attendre votre déclaration d'impôts : une séance individuelle à 78€ vous revient à 39€."),
    ("Le bilan de forme est-il gratuit ?",
     "Oui. Le bilan de forme personnalisé est gratuit : il me permet de comprendre vos objectifs, d'analyser votre situation et d'établir ensemble votre programme de coaching à domicile."),
    ("Dans quelles communes vous déplacez-vous ?",
     "Je me déplace à domicile dans tout le sud-ouest lyonnais, autour de Brignais : " + ", ".join(ZONES) + " et d'autres communes voisines."),
    ("Faut-il avoir du matériel à la maison ?",
     "Non, le matériel est fourni et varié : haltères, TRX, gilets lestés, élastiques… Il suffit d'un peu d'espace chez vous."),
]


# ---------- pages villes ----------
CITIES = [
    dict(slug="coach-sportif-domicile-brignais", name="Brignais", near=["Vourles", "Chaponost", "Saint-Genis-Laval", "Montagny", "Taluyers"],
         intro="Brignais, c'est mon point de départ : je suis installé rue des vents du sud, à quelques minutes de chez vous. Pas de frais de déplacement à prévoir, et une grande souplesse sur les horaires, tôt le matin comme en fin de journée.",
         focus="Beaucoup de mes clients brignairots cherchent à reprendre une activité après une longue pause, à soulager un mal de dos ou à perdre du poids durablement. Les séances se font dans votre salon, votre garage ou votre jardin, avec le matériel que j'apporte."),
    dict(slug="coach-sportif-domicile-chaponost", name="Chaponost", near=["Brignais", "Francheville", "Saint-Genis-Laval", "Sainte-Foy-lès-Lyon"],
         intro="Chaponost est à deux pas de Brignais : je m'y déplace chaque semaine pour des séances de coaching individuelles, en couple ou dans le cadre d'un forfait mensuel.",
         focus="Que vous prépariez une randonnée dans les monts du Lyonnais, que vous vouliez retrouver la forme après une grossesse ou simplement bouger plus, je construis un programme qui s'adapte à votre maison et à votre emploi du temps."),
    dict(slug="coach-sportif-domicile-saint-genis-laval", name="Saint-Genis-Laval", near=["Brignais", "Oullins", "Irigny", "Pierre-Bénite", "Chaponost"],
         intro="Saint-Genis-Laval, je la connais bien : c'est là que j'ai fondé Natif Body. Pour ceux qui préfèrent s'entraîner sans se déplacer, je propose en activité principale un coaching personnalisé exclusivement à domicile.",
         focus="Séances de renforcement, Pilates, mobilité ou perte de poids : l'accompagnement est le même qu'en club, avec un coach diplômé d'État, mais chez vous, sans trajet ni regard des autres."),
    dict(slug="coach-sportif-domicile-oullins", name="Oullins", near=["Pierre-Bénite", "Saint-Genis-Laval", "Sainte-Foy-lès-Lyon", "Irigny"],
         intro="À Oullins, beaucoup de mes clients vivent en appartement. Bonne nouvelle : il suffit de quelques mètres carrés pour une séance complète et efficace.",
         focus="J'adapte les exercices à votre espace et au voisinage : renforcement au poids du corps, élastiques, TRX fixé à une porte, Pilates au sol… Une séance intense sans sauts ni bruit, quand c'est nécessaire."),
    dict(slug="coach-sportif-domicile-sainte-foy-les-lyon", name="Sainte-Foy-lès-Lyon", near=["Oullins", "Francheville", "Tassin-la-Demi-Lune", "Chaponost"],
         intro="Je me déplace à Sainte-Foy-lès-Lyon pour des séances de coaching sportif à domicile, avec la même avance immédiate du crédit d'impôt : la séance individuelle vous revient à 39€.",
         focus="Sport santé, reprise après une blessure, rééquilibrage postural ou préparation physique : on commence par un bilan de forme gratuit pour fixer ensemble des objectifs réalistes, puis je viens chez vous."),
    dict(slug="coach-sportif-domicile-francheville", name="Francheville", near=["Chaponost", "Tassin-la-Demi-Lune", "Sainte-Foy-lès-Lyon", "Brignais"],
         intro="À Francheville, je propose des séances de coaching sportif à domicile pour tous les niveaux, seul ou à deux, avec un programme 100% personnalisé.",
         focus="Coaching en couple, forfait de 8 à 10 séances par mois ou séance ponctuelle : choisissez la formule qui vous convient, je m'occupe du programme, du matériel et du suivi nutritionnel."),
]
CITY_LINKS = "".join(f'<a href="{c["slug"]}.html">{c["name"]}</a>' for c in CITIES)

# ---------- articles ----------
ARTICLES = [
    dict(slug="reprendre-le-sport-apres-50-ans", cat="Sport santé", min=5,
         title="Reprendre le sport après 50 ans : par où commencer ?",
         desc="Reprendre le sport après 50 ans sans se blesser ni se décourager : bilan, progressivité, renforcement et régularité. Les conseils d'un coach sportif à domicile.",
         img="illu-reprendre-50-ans.jpg", alt="Illustration : progression régulière après 50 ans",
         body="""
<p>« Je n'ai plus fait de sport depuis vingt ans, est-ce que ce n'est pas trop tard ? » C'est une des questions que j'entends le plus souvent. La réponse est simple : non. Pierre, un de mes clients, a perdu 16 kg après 50 ans. Ce qui compte, ce n'est pas l'âge, c'est la façon de reprendre.</p>
<h2>1. Commencer par un vrai bilan</h2>
<p>Avant de bouger, on fait le point : vos antécédents (opérations, douleurs, traitements), votre mode de vie, votre sommeil, vos objectifs. Si vous avez une pathologie connue ou que vous n'avez pas fait d'effort depuis longtemps, un avis de votre médecin traitant est une bonne idée avant de démarrer. Le bilan permet ensuite de choisir les bons exercices et d'éviter ceux qui ne vous conviennent pas.</p>
<h2>2. Miser sur le renforcement musculaire</h2>
<p>Avec l'âge, on perd naturellement de la masse musculaire. Le renforcement est donc la priorité : il protège les articulations, améliore la posture, facilite les gestes du quotidien et aide à garder un poids stable. Pas besoin de soulever lourd : élastiques, poids du corps, TRX ou petits haltères suffisent largement au début.</p>
<h2>3. Avancer progressivement</h2>
<p>L'erreur classique, c'est de vouloir rattraper le temps perdu en une semaine. Résultat : courbatures, douleur, découragement. Mieux vaut deux séances régulières par semaine qu'une grosse séance tous les quinze jours. On augmente la difficulté petit à petit, quand le corps est prêt.</p>
<h2>4. Ne pas oublier la mobilité et l'équilibre</h2>
<p>Stretching, Pilates et exercices d'équilibre complètent le renforcement. Ils réduisent les raideurs, améliorent la souplesse et diminuent le risque de chute. Quelques minutes à chaque séance font une vraie différence.</p>
<h2>5. Se faire accompagner</h2>
<p>Un coach adapte les exercices en temps réel, corrige la posture et vous aide à tenir dans la durée. À domicile, vous gagnez en plus le temps du trajet et vous vous entraînez dans un cadre où vous êtes à l'aise. Et grâce au service à la personne, l'avance immédiate du crédit d'impôt divise le prix des séances par deux.</p>
"""),
    dict(slug="mal-de-dos-renforcement-musculaire", cat="Posture & santé", min=4,
         title="Mal de dos : pourquoi le renforcement musculaire peut vous soulager",
         desc="Mal de dos et sédentarité : comment le renforcement musculaire, la mobilité et une bonne posture aident à réduire les douleurs. Conseils d'un coach sportif.",
         img="illu-mal-de-dos.jpg", alt="Illustration : colonne vertébrale renforcée",
         body="""
<p>Le mal de dos est l'une des premières raisons pour lesquelles on me contacte. Position assise prolongée, manque de mouvement, muscles profonds peu sollicités : le dos finit souvent par payer la note. La bonne nouvelle, c'est que l'activité physique adaptée fait partie des meilleures réponses aux douleurs de dos courantes.</p>
<p><em>Important : en cas de douleur aiguë, de douleur qui irradie dans la jambe, d'engourdissement ou après un traumatisme, consultez d'abord votre médecin. Le coaching vient en complément d'un avis médical, jamais à sa place.</em></p>
<h2>Bouger plutôt que se protéger</h2>
<p>Le réflexe naturel est de ne plus bouger pour ne pas avoir mal. Pourtant, pour la plupart des lombalgies communes, le repos prolongé entretient la raideur et la faiblesse musculaire. Le mouvement, dosé et progressif, aide au contraire à retrouver de l'aisance.</p>
<h2>Renforcer la ceinture abdominale et les fessiers</h2>
<p>Les muscles profonds du tronc et les fessiers stabilisent la colonne. Gainage, travail au sol inspiré du Pilates, exercices avec élastiques : on cherche la qualité du geste plutôt que l'intensité. C'est tout l'objet du rééquilibrage postural et du travail proprioceptif.</p>
<h2>Redonner de la mobilité</h2>
<p>Hanches, colonne thoracique, chaînes postérieures : quand une zone est raide, une autre compense, souvent le bas du dos. Des exercices de mobilité réguliers soulagent ces compensations.</p>
<h2>Corriger les habitudes du quotidien</h2>
<p>Poste de travail, façon de porter une charge, temps passé assis : à domicile, je peux observer votre environnement réel et vous donner des conseils concrets, adaptés à votre maison et à votre journée.</p>
"""),
    dict(slug="perdre-du-poids-a-la-maison", cat="Perte de poids", min=5,
         title="Perdre du poids à la maison : ce qui marche vraiment",
         desc="Perdre du poids durablement en s'entraînant à la maison : renforcement, cardio, alimentation et régularité. La méthode d'un coach sportif à domicile.",
         img="illu-perdre-du-poids.jpg", alt="Illustration : courbe de perte de poids",
         body="""
<p>Pas besoin d'une salle de sport pour perdre du poids. Mes clients s'entraînent dans leur salon, leur garage ou leur jardin, et obtiennent des résultats durables. Ce qui fait la différence, ce n'est pas le lieu, c'est la méthode.</p>
<h2>Le muscle avant tout</h2>
<p>On pense souvent qu'il faut faire uniquement du cardio. En réalité, le renforcement musculaire est votre meilleur allié : plus de muscle, c'est une silhouette plus tonique et un corps qui dépense davantage d'énergie au quotidien. L'idéal est d'associer renforcement et séances cardio, en alternance ou en circuit.</p>
<h2>Du cardio intelligent</h2>
<p>Vélo d'appartement, circuits au poids du corps, HIIT adapté à votre niveau : quelques séances bien construites valent mieux que des heures d'effort monotone. L'intensité se dose selon votre condition physique, vos articulations et vos objectifs.</p>
<h2>L'alimentation, la moitié du chemin</h2>
<p>Sans changement dans l'assiette, les résultats restent limités. Pas besoin de régime strict : un plan alimentaire personnalisé, adapté à vos goûts et à votre rythme, est bien plus facile à tenir. C'est pour ça que le plan nutritionnel est inclus dans toutes mes formules.</p>
<h2>La régularité plutôt que la perfection</h2>
<p>Deux séances par semaine pendant six mois transforment davantage qu'un mois à fond suivi d'un abandon. C'est la logique de l'forfait mensuel : 8 à 10 séances par mois, un suivi WhatsApp entre les séances et des ajustements réguliers du programme.</p>
<h2>Mesurer pour progresser</h2>
<p>Poids, tour de taille, photos, sensations, énergie : on suit plusieurs indicateurs. Le poids seul peut stagner alors que la silhouette change. Le suivi régulier permet de rester motivé et d'ajuster au bon moment.</p>
"""),
]

# ---------- briques HTML ----------
def eyebrow(t): return f'<p class="eyebrow">{t}</p>'
def h2(a, red=""): return f'<h2 class="display">{a}{" <span>"+red+"</span>" if red else ""}</h2>'
def btn(label, href=CAL, cls="btn", ext=True):
    tgt = ' target="_blank" rel="noopener"' if ext and href.startswith("http") else ""
    arrow = f'<span class="btn-ar">{ic(I["arrow"],16)}</span>' if cls == "btn" else ""
    return f'<a class="{cls}" href="{href}"{tgt}><span>{label}</span>{arrow}</a>'

def stars():
    return '<span class="stars" role="img" aria-label="5 étoiles sur 5">★★★★★</span>'

# Ajoutez ici vos autres avis Google (texte exact, prénom + initiale) : ils passent automatiquement en carrousel.
REVIEWS = [
    ("Pierre", "Client coaching à domicile", "« Thomas est le coach qui m'a permis de <strong>perdre 16kg</strong>. À plus de 50 ans, je pensais que cela serait difficile et pourtant c'est une réussite. Mais j'ai gagné bien plus que ça : un corps musclé, une énergie retrouvée et une vraie confiance en moi.</p><p><strong>Thomas m'a aidé à devenir la meilleure version de moi-même.</strong> Je recommande Thomas Evrat pour son accompagnement sur le plan sportif et nutritionnel. »"),
]
GOOGLE_URL = "https://share.google/JtmXf1cVXwkMWPiai"  # lien de votre fiche Google (ex. https://g.page/r/...) : affiche le bouton « Voir tous les avis »
AVIS_HREF = GOOGLE_URL or "tarifs.html#avis"
AVIS_ATTR = ' target="_blank" rel="noopener"' if GOOGLE_URL else ""

def review_block():
    figs = "".join(f"""
      <figure class="quote">
        <blockquote><p>{t}</p></blockquote>
        <figcaption><span class="avatar" aria-hidden="true">{n[0]}</span><span>{n}<small>{r} · Avis Google</small></span></figcaption>
      </figure>""" for n, r, t in REVIEWS)
    more = f'<a class="more-link" href="{GOOGLE_URL}" target="_blank" rel="noopener">Voir tous les avis sur Google {ic(I["arrow"],14)}</a>' if GOOGLE_URL else ""
    return f"""
<section class="section" id="avis" aria-labelledby="avis-t">
  <div class="wrap review{' many' if len(REVIEWS) > 1 else ''}">
    <div class="review-head">
      {eyebrow("Ils en parlent")}
      <h2 class="display" id="avis-t">5/5 <span>sur Google</span></h2>
      <p class="muted">{stars()} Avis Google</p>
      {more}
    </div>
    <div class="quotes">{figs}
    </div>
  </div>
</section>"""

def etapes_block(title_tag="h2"):
    cards = "".join(f'''
      <li class="step">
        <span class="step-n">0{i+1}</span>
        <span class="ibox">{ic(I[k])}</span>
        <h3>{t}</h3>
        <p>{d}</p>
      </li>''' for i, (k, t, d) in enumerate(ETAPES))
    return f'''
<section class="section" id="parcours" aria-labelledby="parcours-t">
  <div class="wrap">
    <div class="sec-head">
      {eyebrow("La méthode")}
      <{title_tag} class="display" id="parcours-t">Votre parcours <span>en 4 étapes</span></{title_tag}>
      <p class="lead">Un accompagnement structuré pour des résultats durables</p>
    </div>
    <ol class="steps">{cards}
    </ol>
  </div>
</section>'''

def pourquoi_block():
    items = "".join(f'''
      <li><span class="ibox">{ic(I[k])}</span><div><h3>{t}</h3><p>{d}</p></div></li>''' for k, t, d in POURQUOI)
    return f'''
<section class="section" id="pourquoi" aria-labelledby="pq-t">
  <div class="wrap split">
    <figure class="photo tall"><img src="img/coaching-trx-a-domicile.jpg" alt="Séance de TRX à domicile encadrée par Thomas Evrat, coach sportif" width="1036" height="1036" loading="lazy"></figure>
    <div>
      {eyebrow("À domicile")}
      <h2 class="display" id="pq-t">Pourquoi choisir le coaching <span>à domicile ?</span></h2>
      <ul class="feat">{items}
      </ul>
    </div>
  </div>
</section>'''

def zones_block(h="h2"):
    cs = {c["name"]: c["slug"] for c in CITIES}
    tags = "".join(f'<li><a href="{cs[z]}.html">{z}</a></li>' if z in cs else f"<li>{z}</li>" for z in ZONES)
    return f'''
<section class="section" id="zones" aria-labelledby="zones-t">
  <div class="wrap zones">
    <div>
      {eyebrow("Zones d'intervention")}
      <{h} class="display" id="zones-t">Je me déplace <span>chez vous</span></{h}>
      <p class="lead">Je me déplace chez vous dans tout le sud-ouest lyonnais. Coaching sportif à domicile dans toutes les communes autour de Brignais.</p>
    </div>
    <ul class="tags">{tags}<li class="more">+ autres communes…</li></ul>
  </div>
</section>'''

def tarif_cards():
    out = []
    for t in TARIFS:
        lis = "".join(f"<li>{ic(I['check'],16)}{x}</li>" for x in t["items"])
        badge = '<span class="badge">Meilleur rapport</span>' if t["hot"] else ""
        out.append(f'''
      <article class="price{' hot' if t['hot'] else ''}">
        {badge}
        <h3>{t['name']}</h3>
        <p class="amount"><s>{t['old']}</s> <b>{t['price']}</b> <small>{t['unit']}</small></p>
        <p class="pnote">{t['note']}</p>
        <ul>{lis}</ul>
        {btn("Réserver votre bilan", cls="btn" + ("" if t['hot'] else " btn-ghost"))}
      </article>''')
    return '<div class="prices">' + "".join(out) + "\n    </div>"


def plans_block():
    chip = lambda xs: "".join(f"<li>{ic(I['check'],14)}{x}</li>" for x in xs)
    return f"""
    <div class="plans2">
      <article class="p2 sub">
        <div class="p2-top"><p class="plan-k">Forfait mensuel</p><span class="badge2">Meilleur rapport</span></div>
        <p class="p2-price"><b>280€</b><span>/ mois</span><s>560€</s></p>
        <p class="p2-m">soit <b>32€ la séance</b></p>
        <p class="p2-sub">2 séances par semaine · crédit d'impôt déduit</p>
        <div class="p2-kpi">
          <div class="big"><b>32€</b><span>la séance</span></div>
          <div><b>64€</b><span>par semaine</span></div>
          <div><b>2</b><span>séances / semaine</span></div>
        </div>
        <p class="p2-math">3 360€ par an ÷ 52 semaines ≈ 64€ par semaine, soit environ 32€ la séance à raison de 2 séances.</p>
        <ul class="p2-chips">{chip(["Plan nutritionnel complet","WhatsApp illimité","Suivi de vos résultats chaque mois","Matériel fourni"])}</ul>
        {btn("Réserver votre bilan")}
        <p class="engage2"><span>Engagement 6 mois minimum</span></p>
      </article>
      <article class="p2 carte">
        <div class="p2-top"><p class="plan-k">À la carte</p><span class="badge2 ghost">Sans engagement</span></div>
        <div class="p2-rows">
          <div><span>Séance individuelle<small>1 h à votre domicile</small></span><p><s>78€</s><b>39€</b></p></div>
          <div><span>Séance en couple<small>1 h pour 2 personnes</small></span><p><s>98€</s><b>49€</b></p></div>
        </div>
        <ul class="p2-chips">{chip(["Programme personnalisé","Plan nutritionnel inclus","Suivi WhatsApp","Matériel fourni"])}</ul>
        {btn("Réserver votre bilan", cls="btn btn-ghost")}
      </article>
    </div>
    <div class="calc2" aria-label="Calcul du prix avec le crédit d'impôt">
      <div><span>Prix de la séance</span><b>78€</b></div>
      <i aria-hidden="true">−</i>
      <div><span>Crédit d'impôt immédiat</span><b>50%</b></div>
      <i aria-hidden="true">=</i>
      <div class="hl"><span>Vous payez</span><b>39€</b></div>
      <p>Service à la personne · déduit tout de suite, sans attendre votre déclaration · SAP833753098</p>
    </div>"""

def credit_block():
    return f'''
    <div class="credit">
      <span class="ibox big">{ic(I['euro'],28)}</span>
      <div>
        <h3>Avance immédiate du crédit d'impôt</h3>
        <p>Grâce au service à la personne, vous bénéficiez de <strong>50% de réduction immédiate</strong>. Vous êtes prélevé directement du prix final, sans attendre votre déclaration d'impôts !</p>
      </div>
      <p class="sap">Service à la personne<br><b>SAP833753098</b></p>
    </div>'''

def cta_band():
    return f'''
<section class="cta-band" aria-labelledby="cta-t">
  <div class="wrap">
    {eyebrow("Bilan de forme · Gratuit")}
    <h2 class="display" id="cta-t">Prêt à commencer <span>votre transformation ?</span></h2>
    <p class="lead">Réservez votre bilan de forme personnalisé gratuit. Vous pourrez ensuite démarrer votre première séance directement chez vous.</p>
    <div class="actions">{btn("Réserver votre bilan de forme")}<a class="btn btn-ghost" href="{TEL_HREF}">{TEL}</a></div>
  </div>
</section>'''


# ---------- SEO : titres (≤60) et descriptions (≤155) optimisés ----------
SEO = {
 "index.html": ("Coach sportif à domicile Brignais & Lyon Sud | Thomas Evrat",
   "Coach sportif à domicile à Brignais et dans le sud-ouest lyonnais depuis 2017. Sport santé, perte de poids, mal de dos. -50% crédit d'impôt. Bilan offert."),
 "votre-coach.html": ("Thomas Evrat, coach sportif diplômé BPJEPS à domicile",
   "Coach sportif à domicile depuis 2017, diplômé BPJEPS et certifié Pilates, fondateur de Natif Body. Une approche humaine, ludique et structurée, chez vous."),
 "prestations.html": ("Coaching à domicile : renforcement, perte de poids, Pilates",
   "Renforcement musculaire, perte de poids, mal de dos, Pilates, préparation physique, seniors : 8 façons de vous entraîner chez vous avec un coach diplômé."),
 "tarifs.html": ("Tarifs coach sportif à domicile : dès 32€ la séance",
   "Forfait mensuel 280€ (2 séances/semaine, soit 32€ la séance) ou séance à 39€ : l'avance immédiate du crédit d'impôt divise vos tarifs par deux."),
 "contact.html": ("Bilan de forme gratuit | Coach sportif à domicile Brignais",
   "Réservez en ligne votre bilan de forme gratuit de 30 minutes, sans engagement. Coach sportif à domicile à Brignais et dans tout le sud-ouest lyonnais."),
 "blog.html": ("Le Mag : conseils sport santé d'un coach | Thomas Evrat",
   "Reprendre le sport après 50 ans, soulager le mal de dos, perdre du poids à la maison : les conseils pratiques de Thomas Evrat, coach sportif à domicile."),
 "mentions-legales.html": ("Mentions légales | Thomas Evrat, coach sportif à domicile",
   "Mentions légales du site evrat-coach.fr : éditeur E.I. EVRAT THOMAS, SIRET 833 753 098 00023, hébergement et données personnelles."),
 "mal-de-dos-renforcement-musculaire.html": ("Mal de dos : le renforcement musculaire pour soulager",
   "Pourquoi le renforcement musculaire soulage le mal de dos, quels exercices privilégier et comment reprendre sans risque, chez vous, avec un coach diplômé."),
 "perdre-du-poids-a-la-maison.html": ("Perdre du poids à la maison : ce qui marche vraiment",
   "Musculation, cardio, alimentation, régularité : la méthode d'un coach sportif à domicile pour perdre du poids durablement sans salle de sport."),
 "reprendre-le-sport-apres-50-ans.html": ("Reprendre le sport après 50 ans : par où commencer ?",
   "Reprendre le sport après 50 ans en toute sécurité : bilan, renforcement, mobilité, progression. Les conseils d'un coach sportif à domicile près de Lyon."),
}
for _c in CITIES:
    SEO[_c["slug"] + ".html"] = (f"Coach sportif à domicile à {_c['name']} | Thomas Evrat",
        f"Coach sportif à domicile à {_c['name']} : renforcement, perte de poids, mal de dos, Pilates. Dès 32€ la séance avec -50% de crédit d'impôt. Bilan offert.")
import os as _os, json as _json, glob as _glob
_MAG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "mag")
for _a in ARTICLES: _a.setdefault("date", "2026-12-07")
for _f in sorted(_glob.glob(_os.path.join(_MAG, "*.json"))):
    _d = _json.load(open(_f, encoding="utf-8"))
    if _d.get("slug") and _d["slug"] not in {a["slug"] for a in ARTICLES}:
        ARTICLES.append(_d)
ARTICLES.sort(key=lambda a: a["date"], reverse=True)
ART_DATE = {a["slug"] + ".html": a["date"] for a in ARTICLES}
ARTICLE_SLUGS = {a["slug"] + ".html" for a in ARTICLES}
import re as _re, unicodedata as _ud
_STOP = {"votre","vous","pour","avec","dans","plus","sans","comme","quoi","quels","quelles","cette","entre","chez","coach","sportif","domicile","conseils","thomas","evrat","lyon","sport"}
def _toks(t):
    t = _ud.normalize("NFD", _re.sub(r"<[^>]+>", " ", t.lower()))
    t = "".join(ch for ch in t if not _ud.combining(ch))
    return {w[:6] for w in _re.findall(r"[a-z]{5,}", t) if w not in _STOP}
def _atoks(a): return _toks(a["title"] + " " + a["desc"] + " " + a["cat"])
def related(a, n=3):
    """Articles les plus proches : même catégorie, puis mots communs, puis les plus récents."""
    ta = _atoks(a)
    others = [x for x in ARTICLES if x is not a]
    return sorted(others, key=lambda x: (x["cat"] != a["cat"], -len(ta & _atoks(x)), [-ord(ch) for ch in x["date"]]))[:n]
def city_articles(c, n=3):
    """Articles du Mag les plus en rapport avec les besoins cités sur la page de la ville."""
    tc = _toks(c["intro"] + " " + c["focus"])
    return sorted(ARTICLES, key=lambda x: (-len(tc & _atoks(x)), [-ord(ch) for ch in x["date"]]))[:n]

# ---------- gabarit ----------
NAV = [("votre-coach.html", "Votre coach"), ("prestations.html", "Prestations"),
       ("tarifs.html", "Tarifs"), ("blog.html", "Le Mag"), ("contact.html", "Contact")]

BUSINESS = {
    "@type": ["LocalBusiness", "SportsActivityLocation"],
    "@id": SITE + "/#business",
    "name": "Thomas Evrat — Coach sportif à domicile",
    "alternateName": "E.I. EVRAT THOMAS",
    "description": "Coach sportif à domicile diplômé BPJEPS, spécialisé sport santé & bien-être, dans le sud-ouest lyonnais. 50% d'avance immédiate du crédit d'impôt (service à la personne).",
    "url": SITE + "/",
    "logo": SITE + "/img/logo-evrat-thomas.png",
    "image": SITE + "/img/thomas-evrat-coach-sportif-portrait.jpg",
    "telephone": "+33627142453",
    "email": MAIL,
    "priceRange": "32€ – 280€",
    "address": {"@type": "PostalAddress", "streetAddress": "2 rue des vents du sud",
                "postalCode": "69530", "addressLocality": "Brignais", "addressRegion": "Auvergne-Rhône-Alpes", "addressCountry": "FR"},
    "areaServed": [{"@type": "City", "name": z} for z in ZONES],
    "founder": {"@type": "Person", "name": "Thomas Evrat"},
    "taxID": "83375309800023",
    "geo": {"@type": "GeoCoordinates", "latitude": 45.6740, "longitude": 4.7540},
    "currenciesAccepted": "EUR",
    "knowsAbout": ["Coaching sportif à domicile", "Renforcement musculaire", "Perte de poids", "Mal de dos", "Pilates", "Sport santé", "Préparation physique", "Sport senior"],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Coaching sportif à domicile", "itemListElement": [
        {"@type": "Offer", "name": "Forfait mensuel (2 séances par semaine)", "price": "280", "priceCurrency": "EUR", "description": "Soit 32€ la séance après crédit d'impôt"},
        {"@type": "Offer", "name": "Séance individuelle à domicile (1 h)", "price": "39", "priceCurrency": "EUR"},
        {"@type": "Offer", "name": "Séance en couple à domicile (1 h)", "price": "49", "priceCurrency": "EUR"},
        {"@type": "Offer", "name": "Bilan de forme", "price": "0", "priceCurrency": "EUR"}]},
    "sameAs": list(SOCIAL.values()),
}

def page(slug, title, desc, body, h_active="", extra_ld=None, crumbs=None):
    title, desc = SEO.get(slug, (title, desc))
    url = SITE + "/" + ("" if slug == "index.html" else slug)
    is_art = slug in ARTICLE_SLUGS
    og_img = SITE + "/img/og-image.jpg"; og_w, og_h = 1200, 630
    og_alt = "Thomas Evrat, coach sportif à domicile dans le sud-ouest lyonnais"
    if is_art:
        _art = next(x for x in ARTICLES if x["slug"] + ".html" == slug)
        og_img = SITE + "/img/" + _art["img"]; og_w = og_h = 1200; og_alt = _art["alt"]
    preload = ""
    if slug == "index.html":
        preload = '<link rel="preload" as="image" href="img/thomas-evrat-accroupi-mobile.webp" media="(max-width:760px)" fetchpriority="high"><link rel="preload" as="image" href="img/thomas-evrat-coach-sportif-domicile.webp" media="(min-width:761px)" fetchpriority="high">'
    art_meta = f'<meta property="article:published_time" content="{ART_DATE[slug]}"><meta property="article:author" content="Thomas Evrat">' if is_art else ""
    ld = [dict(BUSINESS, **{"@context": "https://schema.org"})]
    if slug == "index.html":
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Thomas Evrat — Coach sportif à domicile", "inLanguage": "fr-FR", "publisher": {"@id": SITE + "/#business"}})
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + ("" if u == "index.html" else u)}
            for i, (u, n) in enumerate([("index.html", "Accueil")] + crumbs)]})
    if extra_ld: ld += extra_ld
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u == h_active else ""}>{n}</a>' for u, n in NAV)
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{SOC_SVG[n]}</svg></a>' for n, u in SOCIAL.items())
    crumb_html = ""
    if crumbs:
        crumb_html = '<nav class="crumbs wrap" aria-label="Fil d\'Ariane"><a href="index.html">Accueil</a> / <span>' + crumbs[-1][1] + "</span></nav>"
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
{'<base href="/">' if slug == "404.html" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{"" if slug == "404.html" else f'<link rel="canonical" href="{url}">'}
<meta name="robots" content="{'noindex, follow' if slug in ('mentions-legales.html','404.html') else 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'}">
<link rel="alternate" hreflang="fr-FR" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="author" content="Thomas Evrat">
<meta name="theme-color" content="#0B0B0B">
<meta name="geo.region" content="FR-69">
<meta name="geo.placename" content="Brignais">
<meta name="geo.position" content="45.6740;4.7540">
<meta name="ICBM" content="45.6740, 4.7540">
<meta property="og:type" content="{'article' if is_art else 'website'}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Thomas Evrat — Coach sportif à domicile">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta property="og:image:alt" content="{og_alt}">
{art_meta}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{og_alt}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="apple-mobile-web-app-title" content="Evrat Coach">
<meta name="format-detection" content="telephone=no, address=no, email=no, date=no">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600;700;800&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
{preload}
<link rel="stylesheet" href="style.css?v=20261208-10">
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ld[0], ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="hdr">
  <div class="wrap hdr-in">
    <a class="brand" href="index.html" aria-label="Thomas Evrat, coach sportif à domicile — accueil"><img src="img/logo-evrat-thomas.png" alt="Evrat Thomas — Coach sportif à domicile" width="640" height="191"></a>
    <nav class="nav" id="nav" aria-label="Navigation principale">{nav}</nav>
    <a class="btn btn-sm hdr-cta" href="{CAL}" target="_blank" rel="noopener" data-pop>Bilan offert</a>
    <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
  </div>
</header>
<main id="contenu">
{crumb_html}
{body}
</main>
<footer class="ftr">
  <div class="wrap ftr-grid">
    <div class="ftr-brand">
      <img src="img/logo-evrat-thomas.png" alt="Evrat Thomas — Coach sportif à domicile" width="640" height="191" loading="lazy">
      <p>Coach sportif à domicile · Sport santé & bien-être · Sud-Ouest lyonnais, depuis 2017.</p>
      <div class="soc">{soc}</div>
    </div>
    <div><p class="ftr-t">Navigation</p><p class="ftr-links"><a href="index.html">Accueil</a><a href="votre-coach.html">Votre coach</a><a href="prestations.html">Prestations</a><a href="tarifs.html">Tarifs</a><a href="{AVIS_HREF}"{AVIS_ATTR}>Avis Google</a><a href="blog.html">Le Mag</a><a href="contact.html">Contact</a></p></div>
    <div><p class="ftr-t">Coach à domicile</p><p class="ftr-links">{CITY_LINKS}</p></div>
    <div><p class="ftr-t">Contact</p><p class="ftr-links"><a href="{TEL_HREF}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://www.google.com/maps/search/?api=1&query=2+rue+des+vents+du+sud+69530+Brignais" target="_blank" rel="noopener"><span class="addr">2&nbsp;rue des vents du sud</span><span class="addr">69530&nbsp;Brignais</span></a><span class="muted">Sud-Ouest Lyonnais · À domicile</span></p></div>
    <div><p class="ftr-t">Informations légales</p><p class="ftr-links"><span>SIRET : 833 753 098 00023</span><span>SAP : SAP833753098</span><a href="mentions-legales.html">Mentions légales</a></p></div>
  </div>
  <div class="wrap ftr-bot"><span>© 2026 Thomas Evrat — Coach sportif à domicile · Tous droits réservés</span><a href="https://natif-body.fr/" target="_blank" rel="noopener">Natif Body, le club</a></div>
</footer>
<a class="float-cta" href="{CAL}" target="_blank" rel="noopener">{ic(I['cal'],18)}<span>Réserver mon bilan</span></a>
<dialog class="pop" id="pop" aria-labelledby="pop-t">
  <div class="pop-in">
    <figure class="pop-img"><img src="img/coaching-gainage-popup.jpg" alt="Séance de coaching à domicile avec Thomas Evrat" width="1070" height="800" loading="lazy"></figure>
    <div class="pop-txt">
      <p class="eyebrow">Bilan de forme · Gratuit</p>
      <h2 class="display sm" id="pop-t">Votre bilan de forme <span>est offert.</span></h2>
      <p>30 minutes pour faire connaissance, avant votre première séance chez vous :</p>
      <ol class="pop-steps">
        <li><b>Vos objectifs</b><span>Ce que vous voulez changer, vos contraintes.</span></li>
        <li><b>Votre situation</b><span>Niveau, morphologie, éventuelles douleurs.</span></li>
        <li><b>Votre programme</b><span>Établi ensemble, à domicile.</span></li>
      </ol>
      <div class="pop-act"><a class="btn" href="{CAL}" target="_blank" rel="noopener">Choisir mon créneau</a><a class="more-link" href="https://wa.me/33627142453" target="_blank" rel="noopener">Ou par WhatsApp →</a></div>
      <p class="pop-note">100% gratuit · Sans engagement · −50% de crédit d'impôt sur les séances</p>
    </div>
    <button class="pop-x" type="button" aria-label="Fermer" autofocus>×</button>
  </div>
</dialog>
<div class="mbar" role="group" aria-label="Réserver ou contacter">
  <a class="mbar-main" href="{CAL}" target="_blank" rel="noopener">{ic(I['cal'],18)}<span>Bilan offert</span></a>
  <a class="mbar-wa" href="https://wa.me/33627142453" target="_blank" rel="noopener" aria-label="WhatsApp"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zM12 0a12 12 0 0 0-10.3 18L0 24l6.2-1.6A12 12 0 1 0 12 0z"/></svg></a>
  <a class="mbar-tel" href="{TEL_HREF}" aria-label="Appeler le {TEL}">{ic(I['phone'],20)}</a>
</div>
<script>
document.addEventListener('click',function(e){{var b=e.target.closest('.read-more');if(!b)return;var t=document.getElementById(b.getAttribute('aria-controls'));var o=t.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'Réduire':'Lire la suite';}});
document.addEventListener('click',function(e){{var c=e.target.closest('.cards.full .card');if(c&&window.matchMedia('(max-width:760px)').matches){{c.classList.toggle('open');}}}});
(function(){{var mb=document.querySelector('.mbar'),ha=document.querySelector('.hero .actions,.page-hero .actions');if(!mb||!ha||!('IntersectionObserver' in window))return;new IntersectionObserver(function(e){{mb.classList.toggle('hide',e[0].isIntersecting)}}).observe(ha);}})();
(function(){{
  var b=document.querySelector('.burger'),n=document.getElementById('nav');
  b.addEventListener('click',function(){{var o=document.body.classList.toggle('menu-open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Fermer le menu':'Ouvrir le menu');}});
  n.querySelectorAll('a').forEach(function(a){{a.addEventListener('click',function(){{document.body.classList.remove('menu-open');b.setAttribute('aria-expanded',false);}});}});
  var h=document.querySelector('.hdr');window.addEventListener('scroll',function(){{h.classList.toggle('scrolled',window.scrollY>10);}},{{passive:true}});
  if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
  document.querySelectorAll('.reveal').forEach(function(el){{io.observe(el);}});}}else{{document.querySelectorAll('.reveal').forEach(function(el){{el.classList.add('in');}});}}
  document.querySelectorAll('[data-carousel]').forEach(function(t){{
    var nav=t.parentElement.querySelector('.car-nav');if(!nav)return;
    nav.querySelectorAll('.car-btn').forEach(function(bt){{bt.addEventListener('click',function(){{var c=t.querySelector(':scope > *');var w=c?c.getBoundingClientRect().width+20:300;t.scrollBy({{left:w*parseInt(bt.dataset.dir),behavior:'smooth'}});}});}});
  }});
  var cw=document.querySelector('.calendly-inline-widget');
  if(cw){{var tries=0;var iv=setInterval(function(){{tries++;if(cw.querySelector('iframe')){{cw.closest('.cal').classList.add('loaded');clearInterval(iv);}}else if(tries>40){{clearInterval(iv);}}}},250);}}
  var d=document.getElementById('pop');
  if(d&&d.showModal){{
    var seen=false;try{{seen=sessionStorage.getItem('pop')==='1'}}catch(e){{}}
    var open=function(){{if(seen||d.open)return;seen=true;try{{sessionStorage.setItem('pop','1')}}catch(e){{}}d.showModal();}};
    var close=function(){{d.classList.add('out');setTimeout(function(){{d.classList.remove('out');d.close();}},200);}};
    d.querySelector('.pop-x').addEventListener('click',close);
    d.addEventListener('click',function(e){{if(e.target===d)close();}});
    d.addEventListener('cancel',function(e){{e.preventDefault();close();}});
    d.querySelectorAll('a').forEach(function(a){{a.addEventListener('click',function(){{setTimeout(close,300);}});}});
    if(!seen){{
      if(document.readyState==='complete')setTimeout(open,1200);else window.addEventListener('load',function(){{setTimeout(open,1200);}});
    }}
    document.querySelectorAll('[data-pop]').forEach(function(x){{x.addEventListener('click',function(e){{e.preventDefault();seen=false;open();}});}});
  }}
}})();
</script>
</body>
</html>
'''

def reveal(html):  # anime l'entrée des sections
    return html.replace('<section class="section"', '<section class="section reveal"')

# ================= PAGES =================
def presta_grid(full=False):
    cards = []
    for k, t, a, d in PRESTA:
        txt = d if full else d.split(". ")[0].replace("<strong>Ma spécialité</strong> : ", "") + "."
        cards.append(f'''
      <article class="card" id="{a}">
        <span class="ibox">{ic(I[k])}</span>
        <h3>{t}</h3><span class="acc-ch" aria-hidden="true"></span>
        <p>{txt}</p>
        {'' if full else f'<a class="more-link" href="prestations.html#{a}">En savoir plus {ic(I["arrow"],14)}</a>'}
      </article>''')
    return '<div class="cards' + (' full' if full else '') + '">' + "".join(cards) + "\n    </div>"

stats = "".join(f"<li>{x}</li>" for x in ["Coach depuis 2017", "Diplômé BPJEPS", "Certifié Pilates", "−50% crédit d'impôt"])

SHORT_STEPS = ["Vos besoins, vos objectifs, vos contraintes.", "100% sur-mesure, adapté à votre morphologie.", "Chez vous, avec un suivi rigoureux.", "Plan nutritionnel et WhatsApp entre les séances."]

def steps_teaser():
    lis = "".join(f'<li class="step"><span class="step-n">0{i+1}</span><span class="ibox">{ic(I[k])}</span><h3>{t}</h3><p>{SHORT_STEPS[i]}</p></li>' for i,(k,t,d) in enumerate(ETAPES))
    return lis

def presta_teaser():
    return "".join(f'<a class="ptile" href="prestations.html#{a}"><span class="ibox">{ic(I[k])}</span><span>{t}</span>{ic(I["arrow"],16)}</a>' for k,t,a,d in PRESTA)

def price_teaser():
    rows = "".join(f'<li><span>{t["name"]}</span><span class="pt-p"><s>{t["old"]}</s> <b>{t["price"]}</b> <small>{t["unit"]}</small></span></li>' for t in [TARIFS[0], TARIFS[2], TARIFS[1]])
    return rows

def art_card(a):
    return f"""<a class="acard" href="{a['slug']}.html">
      <img src="img/{a['img']}" alt="{a['alt']}" loading="lazy" width="1092" height="1120">
      <span class="acat">{a['cat']} · {a['min']} min</span>
      <h3>{a['title']}</h3>
    </a>"""


index_body = f"""
<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-txt">
      {eyebrow("Brignais · Sud-Ouest lyonnais · À domicile")}
      <h1 class="display xl">Thomas Evrat <span>coach sportif à domicile.</span></h1>
      <p class="hero-sub">Coach Sportif à Domicile | Sport Santé & Bien-être</p>
      <p class="hero-lead">Depuis 2017, j'accompagne des femmes et des hommes dans tout le sud-ouest lyonnais à reprendre le sport <strong>directement chez eux</strong> avec une approche tournée vers la santé, le bien-être et des résultats durables.</p>
      <div class="actions">{btn("Réserver votre bilan de forme")}<a class="btn btn-ghost" href="{TEL_HREF}">{TEL}</a></div>
      <p class="rating"><a href="{AVIS_HREF}"{AVIS_ATTR}>{stars()} 5/5 · Avis Google</a></p>
    </div>
    <figure class="hero-img">
      <picture><source media="(max-width:760px)" srcset="img/thomas-evrat-accroupi-mobile.webp" type="image/webp"><source media="(max-width:760px)" srcset="img/thomas-evrat-accroupi-mobile.jpg"><source srcset="img/thomas-evrat-coach-sportif-domicile.webp" type="image/webp"><img fetchpriority="high" src="img/thomas-evrat-coach-sportif-domicile.jpg" alt="Thomas Evrat, coach sportif à domicile à Brignais et dans le sud-ouest lyonnais" width="868" height="1288"></picture>
      <span class="chip c1">{stars()}<b>5/5</b> avis Google</span>
      <span class="chip c2"><b>−50%</b> crédit d'impôt immédiat</span>
      <span class="chip c3"><i class="dot"></i>Bilan de forme offert</span>
    </figure>
  </div>
  <div class="wrap"><ul class="kpis">
    <li><b>2017</b><span>Coach depuis</span></li>
    <li><b>5/5</b><span>Avis Google</span></li>
    <li><b>−50%</b><span>Crédit d'impôt immédiat</span></li>
    <li><b>15+</b><span>Communes desservies</span></li>
  </ul></div>
  <div class="ticker" aria-hidden="true"><div class="ticker-in">{"".join(f"<span>{x}</span><i>●</i>" for x in ["Coaching à domicile","Sport santé & bien-être","Bilan de forme gratuit","−50% crédit d'impôt immédiat","Brignais & sud-ouest lyonnais","Plan nutritionnel inclus"]*3)}</div></div>
</section>

<section class="section" id="decouvrir" aria-labelledby="dec-t">
  <div class="wrap">
    <div class="sec-head row">
      <div>{eyebrow("Découvrir")}
      <h2 class="display" id="dec-t">Tout pour reprendre le sport <span>chez vous</span></h2></div>
      <div class="car-nav"><button type="button" class="car-btn" data-dir="-1" aria-label="Précédent">{ic(I['arrow'],18)}</button><button type="button" class="car-btn" data-dir="1" aria-label="Suivant">{ic(I['arrow'],18)}</button></div>
    </div>
    <div class="doors" data-carousel>
      <a class="door big" href="votre-coach.html">
        <img src="img/thomas-evrat-kettlebell.jpg" alt="Thomas Evrat soulève une kettlebell en extérieur" width="1100" height="1650" loading="lazy">
        <span class="door-txt"><span class="door-k">Votre coach</span><b>Une passion <i>devenue profession</i></b><span class="door-l">Mon approche et la méthode en 4 étapes {ic(I['arrow'],16)}</span></span>
      </a>
      <a class="door" href="prestations.html">
        <img src="img/coaching-trx-a-domicile.jpg" alt="Thomas Evrat coache une cliente au TRX dans son salon" width="1344" height="896" loading="lazy">
        <span class="door-txt"><span class="door-k">Prestations</span><b>8 façons de <i>vous entraîner</i></b><span class="door-l">Renforcement, Pilates, perte de poids… {ic(I['arrow'],16)}</span></span>
      </a>
      <a class="door" href="tarifs.html">
        <img src="img/coaching-velo-domicile-recadre.jpg" alt="Thomas Evrat coache un client sur vélo à domicile" width="890" height="890" loading="lazy">
        <span class="door-txt"><span class="door-k">Tarifs</span><b>Dès 32€ <i>la séance</i></b><span class="door-l">Forfait ou à la carte, −50% de crédit d'impôt {ic(I['arrow'],16)}</span></span>
      </a>
      <a class="door" href="blog.html">
        <img src="img/coaching-roue-abdos-paysage.jpg" alt="Thomas Evrat corrige un client à la roue abdominale" width="970" height="845" loading="lazy">
        <span class="door-txt"><span class="door-k">Le Mag</span><b>Conseils <i>de coach</i></b><span class="door-l">Reprise, mal de dos, perte de poids {ic(I['arrow'],16)}</span></span>
      </a>
      <a class="door" href="contact.html">
        <img src="img/thomas-evrat-coaching-fentes.jpg" alt="Thomas Evrat, coach sportif, pendant une séance" width="800" height="1000" loading="lazy">
        <span class="door-txt"><span class="door-k">Contact</span><b>Bilan <i>gratuit</i></b><span class="door-l">Brignais & sud-ouest lyonnais {ic(I['arrow'],16)}</span></span>
      </a>
    </div>
  </div>
</section>

<section class="section methode" id="methode" aria-labelledby="parcours-t">
  <div class="wrap meth-grid">
    <div class="meth-side">
      {eyebrow("La méthode")}
      <h2 class="display" id="parcours-t">Votre parcours <span>en 4 étapes</span></h2>
      <p class="lead">Un accompagnement structuré pour des résultats durables : on mesure, on construit, on s'entraîne, on ajuste.</p>
      <figure class="meth-img"><img src="img/coaching-gainage-recadre.jpg" alt="Thomas Evrat corrige le gainage d'un client chez lui" width="930" height="725" loading="lazy"><figcaption>Séance chez un client : chaque position est contrôlée et corrigée.</figcaption></figure>
    </div>
    <ol class="meth-steps">{"".join(f'''<li><span class="m-num">0{i+1}</span><div><span class="m-tag">{tag}</span><h3>{t}</h3><p>{d}</p></div></li>''' for i,((k,t,d),tag) in enumerate(zip(ETAPES,["Gratuit · 30 min","Avant la 1re séance","Chez vous · 1 h","Entre les séances"])))}
      <li class="m-end">{btn("Commencer par le bilan gratuit")}</li>
    </ol>
  </div>
</section>

<section class="section" id="pourquoi" aria-labelledby="pq-t">
  <div class="wrap why-grid">
    <div>
      {eyebrow("À domicile")}
      <h2 class="display" id="pq-t">Le sport vient <span>à vous.</span></h2>
      <p class="lead">Pas de trajet, pas d'horaires imposés, pas de regard des autres : vous vous entraînez chez vous, avec un coach rien que pour vous.</p>
    </div>
    <ul class="why2">
      <li><b>0 min</b><h3>Confort</h3><p>Entraînez-vous chez vous, sans perte de temps dans les transports</p></li>
      <li><b>100%</b><h3>Personnalisé</h3><p>Programme 100% adapté à vos objectifs et votre niveau</p></li>
      <li><b>Vos horaires</b><h3>Flexible</h3><p>Horaires adaptés à votre emploi du temps</p></li>
      <li><b>−50%</b><h3>Économique</h3><p>50% de réduction immédiate grâce à l'avance du crédit d'impôt</p></li>
    </ul>
  </div>
</section>

<section class="section" id="transformations" aria-labelledby="tr-t">
  <div class="wrap">
    <div class="sec-head row">
      <div>{eyebrow("Ils m'ont fait confiance")}
      <h2 class="display" id="tr-t">Des résultats, <span>pas des promesses.</span></h2></div>
      <div class="car-nav"><button type="button" class="car-btn" data-dir="-1" aria-label="Précédent">{ic(I['arrow'],18)}</button><button type="button" class="car-btn" data-dir="1" aria-label="Suivant">{ic(I['arrow'],18)}</button></div>
    </div>
    <div class="transfos" data-carousel>
      <figure class="tf">
        <img src="img/transformation-pierre.jpg" alt="Transformation de Pierre, avant et après son coaching à domicile" width="1000" height="1005" loading="lazy">
        <figcaption><b>Pierre</b><span class="tf-tag">−16 kg</span><small>À plus de 50 ans · coaching sportif et nutritionnel à domicile</small></figcaption>
      </figure>
      <figure class="tf">
        <img src="img/transformation-cindy.jpg" alt="Transformation de Cindy, avant et après son coaching à domicile" width="1000" height="1005" loading="lazy">
        <figcaption><b>Cindy</b><span class="tf-tag">Silhouette affinée</span><small>Coaching à domicile · renforcement et nutrition</small></figcaption>
      </figure>
    </div>
    <p class="tf-note">Chaque parcours est individuel : les résultats dépendent du point de départ, de la régularité et des objectifs. Photos publiées avec l'accord de nos clients.</p>
  </div>
</section>

<section class="section" id="avis" aria-label="Avis Google">
  <div class="wrap">
    <figure class="avis-line">
      <p class="stars-big"><a href="{AVIS_HREF}"{AVIS_ATTR}>{stars()}<span>5/5 · Avis Google</span></a></p>
      <blockquote>« Thomas est le coach qui m'a permis de perdre 16kg. À plus de 50 ans, je pensais que cela serait difficile et pourtant c'est une réussite. »</blockquote>
      <figcaption>Pierre, client coaching à domicile · <a href="{AVIS_HREF}"{AVIS_ATTR}>Voir les avis Google</a></figcaption>
    </figure>
  </div>
</section>

<section class="section" id="zones" aria-labelledby="zones-t">
  <div class="wrap zone-line">
    {eyebrow("Zones d'intervention")}
    <h2 class="display sm" id="zones-t">Brignais, Chaponost, Saint-Genis-Laval, Oullins… <span>je me déplace chez vous</span></h2>
    <ul class="tags">{"".join(f'<li><a href="{c["slug"]}.html">{c["name"]}</a></li>' for c in CITIES)}<li class="more"><a href="contact.html#zones">+ autres communes</a></li></ul>
  </div>
</section>

{cta_band()}
"""

coach_body = f'''
<section class="page-hero">
  <div class="wrap split">
    <div>
      {eyebrow("Votre coach")}
      <h1 class="display xl">Votre coach, <span>Thomas Evrat</span></h1>
      <p class="hero-sub">Une passion devenue profession · Coach sportif à domicile | Sport santé & bien-être</p>
      <p class="hero-lead">Depuis 2017, j'accompagne des femmes et des hommes dans tout le sud-ouest lyonnais à reprendre le sport avec une approche tournée vers la santé, le bien-être et des résultats durables.</p>
      <div class="actions">{btn("Réserver votre bilan de forme")}</div>
    </div>
    <figure class="photo"><picture><source media="(max-width:760px)" srcset="img/thomas-evrat-coach-exterieur-mobile.webp" type="image/webp"><source media="(max-width:760px)" srcset="img/thomas-evrat-coach-exterieur-mobile.jpg"><source srcset="img/thomas-evrat-coach-exterieur.webp" type="image/webp"><img fetchpriority="high" src="img/thomas-evrat-coach-exterieur.jpg" alt="Thomas Evrat, coach sportif à domicile dans le sud-ouest lyonnais" width="1600" height="1066"></picture></figure>
  </div>
</section>

<section class="section reveal" aria-labelledby="approche-t">
  <div class="wrap split rev">
    <figure class="photo"><img src="img/seance-coaching-client.jpg" alt="Thomas Evrat félicite un client à la fin d'une séance de coaching" width="1092" height="1120" loading="lazy"></figure>
    <div>
      {eyebrow("Coaching sportif à domicile")}
      <h2 class="display" id="approche-t">Une approche humaine, <span>ludique et structurée</span></h2>
      <p><strong>Mon objectif :</strong> vous faire bouger mieux, vous sentir mieux dans votre corps, retrouver de l'énergie, diminuer les douleurs et reprendre confiance, <strong>sans pression et sans vous dégoûter du sport</strong>.</p>
      <div class="more-txt" id="approche-plus">
      <p>Grâce à mon accompagnement personnalisé <strong>à votre domicile</strong>, je vous aide à <strong>progresser à votre rythme</strong> avec des séances <strong>adaptées, ludiques et motivantes</strong>. Et surtout, avec une méthode qui a permis à de nombreuses personnes de se transformer durablement.</p>
      <p>Je suis <strong>spécialisé dans le sport santé et bien-être</strong>, avec une approche qui respecte votre corps et vos objectifs. J'ai fondé <a href="https://natif-body.fr/" target="_blank" rel="noopener"><strong>NATIF BODY</strong></a>, club de référence du coaching dans l'ouest lyonnais, et <strong>je propose en activité principale mes services de coaching personnalisé exclusivement à domicile</strong>.</p>
      </div>
      <button class="read-more" type="button" aria-controls="approche-plus" aria-expanded="false">Lire la suite</button>
      <p class="callout"><strong>Avantage fiscal :</strong> Bénéficiez de <strong>50% de réduction d'impôt immédiate</strong> grâce au service à la personne. Vous ne payez que la moitié du prix affiché !</p>
      <ul class="pills">{"".join(f"<li>{h}</li>" for h in HIGHLIGHTS)}</ul>
    </div>
  </div>
</section>


{cta_band()}
'''

presta_full = []
imgs = {1: ("coaching-trx-a-domicile.jpg", "Séance sport santé avec TRX à domicile", 1036, 1036),
        3: ("renforcement-musculaire-elastique.jpg", "Préparation physique avec élastique de résistance", 1092, 1120),
        6: ("coaching-velo-domicile-brignais.jpg", "Séance cardio haute intensité sur vélo à domicile", 1344, 896)}
presta_body = f'''
<section class="page-hero">
  <div class="wrap">
    {eyebrow("Prestations")}
    <h1 class="display xl">Mes prestations <span>à domicile</span></h1>
    <p class="hero-lead">Un accompagnement sur-mesure directement chez vous. 8 disciplines, un seul coach, et un programme 100% adapté à votre morphologie, votre niveau et vos objectifs.</p>
    <div class="actions">{btn("Réserver votre bilan de forme")}<a class="btn btn-ghost" href="tarifs.html">Voir les tarifs</a></div>
  </div>
</section>

<section class="section reveal" aria-labelledby="presta-h">
  <div class="wrap">
    <h2 class="sr-only" id="presta-h">Les 8 prestations de coaching sportif à domicile</h2>
    {presta_grid(full=True)}
  </div>
</section>

<section class="section reveal" aria-label="Photos">
  <div class="wrap gallery g3">
    <figure><img src="img/illu-renforcement.jpg" alt="Illustration : haltère, renforcement musculaire" width="1200" height="1200" loading="lazy"><figcaption>Renforcement musculaire<small>Charges libres, TRX, gilets lestés</small></figcaption></figure>
    <figure><img src="img/illu-cardio.jpg" alt="Illustration : tracé cardiaque, cardio" width="1200" height="1200" loading="lazy"><figcaption>Perte de poids & cardio<small>Entraînement + plan nutritionnel</small></figcaption></figure>
    <figure class="suivi-fig">
      <div class="suivi" role="img" aria-label="Exemple d'écran de suivi : séances réalisées, objectifs et message du coach sur WhatsApp">
        <p class="sv-h"><span>Votre suivi</span><em>Semaine 6</em></p>
        <div class="sv-row"><span>Séances réalisées</span><b>9 / 10</b><i style="--w:90%"></i></div>
        <div class="sv-row"><span>Objectif du mois</span><b>75%</b><i style="--w:75%"></i></div>
        <div class="sv-row"><span>Plan nutritionnel</span><b>À jour</b><i style="--w:100%"></i></div>
        <div class="sv-msg"><span class="sv-av">T</span><p>Bravo pour cette semaine ! Mardi, on augmente un peu les charges.<small>WhatsApp · 18:42</small></p></div>
        <p class="sv-note">Exemple de suivi</p>
      </div>
      <figcaption>Suivi personnalisé<small>WhatsApp entre les séances</small></figcaption>
    </figure>
  </div>
</section>

{cta_band()}
'''

tarifs_body = f'''
<section class="page-hero">
  <div class="wrap">
    {eyebrow("Tarifs")}
    <div class="split tarifs-hero">
      <div>
        <h1 class="display xl">Forfait mensuel <span>ou à la carte</span></h1>
        <p class="hero-lead">Transparence et simplicité avec l'avance immédiate du crédit d'impôt. Les prix affichés sont ceux que vous payez réellement.</p>
      </div>
      <figure class="photo"><img src="img/thomas-evrat-ballon-kettlebell.jpg" alt="Thomas Evrat avec son matériel de coaching à domicile" width="1600" height="1066" fetchpriority="high"></figure>
    </div>
  </div>
</section>

<section class="section reveal" aria-label="Formules">
  <div class="wrap">
    {plans_block()}
  </div>
</section>

{review_block()}

<section class="section reveal" id="faq" aria-labelledby="faq-t">
  <div class="wrap faq">
    <div>{eyebrow("FAQ")}<h2 class="display" id="faq-t">Questions <span>fréquentes</span></h2></div>
    <div>{"".join(f'<details><summary>{q}<i aria-hidden="true">+</i></summary><p>{a}</p></details>' for q, a in FAQ)}</div>
  </div>
</section>

{cta_band()}
'''

contact_body = f'''
<section class="page-hero">
  <div class="wrap">
    {eyebrow("Contact")}
    <h1 class="display xl">Réservez votre <span>bilan de forme gratuit</span></h1>
    <p class="hero-lead">Prêt à commencer votre transformation ?</p>
  </div>
</section>

<section class="section reveal" aria-labelledby="bilan-t">
  <div class="wrap booking">
    <div>
      <h2 class="display sm" id="bilan-t">Votre bilan <span>en 3 temps</span></h2>
      <p class="m-hide">Réservez votre rendez-vous en ligne pour effectuer votre <strong>bilan de forme personnalisé gratuit</strong>. Cet entretien me permettra de comprendre vos objectifs, d'analyser votre situation et d'établir ensemble votre programme de coaching à domicile. Vous pourrez ensuite démarrer votre première séance directement chez vous.</p>
      <ol class="mini-steps">
        <li><b>Vos objectifs</b><span>Ce que vous voulez changer, vos contraintes.</span></li>
        <li><b>Votre situation</b><span>Niveau, morphologie, éventuelles douleurs.</span></li>
        <li><b>Votre programme</b><span>Établi ensemble, puis première séance chez vous.</span></li>
      </ol>
      <ul class="chips"><li>{ic(I['check'],14)} 100% gratuit</li><li>{ic(I['check'],14)} Sans engagement</li><li>{ic(I['check'],14)} 30 minutes</li></ul>
      <div class="actions">{btn("Réserver votre bilan de forme")}</div>
      <div class="contact-box">
        <h3>Ou contactez-moi directement</h3>
        <p class="m-hide">Envie d'échanger avant de réserver ? Envoyez-moi un email ou appelez-moi avec vos disponibilités et vos objectifs, je vous répondrai rapidement !</p>
        <ul class="coords">
          <li><span class="ibox">{ic(I['phone'])}</span><div><b>Contact</b><a href="{TEL_HREF}">{TEL}</a><a href="mailto:{MAIL}?subject=Demande%20de%20bilan%20de%20forme%20personnalis%C3%A9">{MAIL}</a></div></li>
          <li><span class="ibox">{ic(I['pin'])}</span><div><b>Adresse</b><a href="https://www.google.com/maps/search/?api=1&query=2+rue+des+vents+du+sud+69530+Brignais" target="_blank" rel="noopener"><span class="addr">2&nbsp;rue des vents du sud</span><span class="addr">69530&nbsp;Brignais</span></a></div></li>
          <li><span class="ibox">{ic(I['map'])}</span><div><b>Intervention</b><span>Sud-Ouest Lyonnais<br>À domicile</span></div></li>
        </ul>
        <a class="btn btn-ghost" href="mailto:{MAIL}?subject=Demande%20de%20bilan%20de%20forme%20personnalis%C3%A9">Envoyer un email</a>
      </div>
    </div>
    <div class="cal">
      <div class="cal-fallback">
        <img src="img/coaching-trx-a-domicile.jpg" alt="Thomas Evrat coache une cliente au TRX chez elle" width="1344" height="896" loading="lazy">
        <div class="cal-fb-txt">
          <p class="eyebrow">Agenda en ligne</p>
          <h3>Choisissez votre créneau</h3>
          <p>30 minutes, gratuit et sans engagement. Confirmation immédiate.</p>
          {btn("Ouvrir l'agenda")}
        </div>
      </div>
      <div class="calendly-inline-widget" data-url="{CAL}?hide_gdpr_banner=1&amp;background_color=141312&amp;text_color=f3efe8&amp;primary_color=b8261d" style="min-width:300px;height:700px"></div>
      <noscript><a class="btn" href="{CAL}">Réserver sur Calendly</a></noscript>
    </div>
  </div>
</section>
<script src="https://assets.calendly.com/assets/external/widget.js" async></script>

{zones_block()}
'''

legal_body = f'''
<section class="page-hero">
  <div class="wrap">
    {eyebrow("Informations légales")}
    <h1 class="display xl">Mentions <span>légales</span></h1>
  </div>
</section>
<section class="section legal">
  <div class="wrap narrow">
    <h2>Éditeur du site</h2>
    <p>E.I. EVRAT THOMAS — Thomas Evrat, coach sportif à domicile (entreprise individuelle)<br>2 rue des vents du sud, 69530 Brignais<br>Téléphone : <a href="{TEL_HREF}">{TEL}</a> · Email : <a href="mailto:{MAIL}">{MAIL}</a><br>SIRET : 833 753 098 00023<br>Déclaration Services à la personne : SAP833753098</p>
    <p>Directeur de la publication : Thomas Evrat.</p>
    <h2>Hébergement</h2>
    <p>GitHub Pages — GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
    <h2>Avance immédiate du crédit d'impôt</h2>
    <p>Les prestations de coaching sportif à domicile relèvent des services à la personne et ouvrent droit à un crédit d'impôt de 50%, versé de façon immédiate via le service d'avance immédiate de l'URSSAF, dans les conditions prévues par la loi.</p>
    <h2>Données personnelles</h2>
    <p>Ce site ne collecte aucune donnée via formulaire. La prise de rendez-vous est assurée par Calendly ; les informations saisies servent uniquement à organiser votre bilan de forme. Vous pouvez demander l'accès, la rectification ou la suppression de vos données à <a href="mailto:{MAIL}">{MAIL}</a>.</p>
    <h2>Propriété intellectuelle</h2>
    <p>Les textes, photos et logos de ce site sont la propriété de Thomas Evrat. Toute reproduction sans autorisation est interdite.</p>
  </div>
</section>
'''

FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
OFFERS_LD = {"@context": "https://schema.org", "@type": "Service", "serviceType": "Coaching sportif à domicile",
             "provider": {"@id": SITE + "/#business"}, "areaServed": "Sud-Ouest lyonnais",
             "offers": [{"@type": "Offer", "name": t["name"], "price": t["price"].rstrip("€"), "priceCurrency": "EUR",
                         "description": t["note"]} for t in TARIFS]}
PERSON_LD = {"@context": "https://schema.org", "@type": "Person", "name": "Thomas Evrat", "jobTitle": "Coach sportif à domicile",
             "image": SITE + "/img/thomas-evrat-coach-exterieur.jpg", "worksFor": {"@id": SITE + "/#business"},
             "hasCredential": ["BPJEPS", "Certification Pilates"], "sameAs": list(SOCIAL.values())}
REVIEW_LD = {"@context": "https://schema.org", "@type": "Review", "itemReviewed": {"@id": SITE + "/#business"},
             "author": {"@type": "Person", "name": "Pierre"}, "reviewRating": {"@type": "Rating", "ratingValue": 5, "bestRating": 5},
             "reviewBody": "Thomas est le coach qui m'a permis de perdre 16kg. À plus de 50 ans, je pensais que cela serait difficile et pourtant c'est une réussite."}

PAGES = [
    ("index.html", "Coach sportif à domicile à Brignais & sud-ouest lyonnais | Thomas Evrat",
     "Thomas Evrat, coach sportif à domicile diplômé BPJEPS depuis 2017 : sport santé, perte de poids, Pilates, renforcement. Brignais, Chaponost, Saint-Genis-Laval… 50% de crédit d'impôt immédiat.",
     index_body, "", [REVIEW_LD], None),
    ("votre-coach.html", "Thomas Evrat, votre coach sportif à domicile | Diplômé BPJEPS, certifié Pilates",
     "Coach depuis 2017, diplômé BPJEPS et certifié Pilates, fondateur de Natif Body : une approche humaine, ludique et structurée du coaching à domicile dans le sud-ouest lyonnais.",
     coach_body, "votre-coach.html", [PERSON_LD], [("votre-coach.html", "Votre coach")]),
    ("prestations.html", "Prestations de coaching à domicile : renforcement, perte de poids, Pilates | Thomas Evrat",
     "Renforcement musculaire, sport santé, perte de poids, préparation physique, Pilates, posture, HIIT et nutrition : 8 prestations de coaching sportif à domicile autour de Brignais.",
     presta_body, "prestations.html",
     [{"@context": "https://schema.org", "@type": "ItemList", "name": "Prestations de coaching sportif à domicile", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": p[1], "serviceType": p[1],
         "description": re.sub(r"<[^>]+>", "", p[3]), "url": SITE + "/prestations.html#" + p[2],
         "provider": {"@id": SITE + "/#business"}, "areaServed": "Sud-Ouest lyonnais"}} for i, p in enumerate(PRESTA)]}],
     [("prestations.html", "Prestations")]),
    ("tarifs.html", "Tarifs coach sportif à domicile dès 32€ la séance (crédit d'impôt déduit) | Thomas Evrat",
     "Forfait 280€/mois (2 séances par semaine, soit 32€ la séance) ou à la carte dès 39€ : l'avance immédiate du crédit d'impôt divise vos tarifs par deux. Sud-ouest lyonnais.",
     tarifs_body, "tarifs.html", [OFFERS_LD, FAQ_LD], [("tarifs.html", "Tarifs")]),
    ("contact.html", "Contact & bilan de forme gratuit | Coach sportif à domicile Brignais",
     "Réservez en ligne votre bilan de forme gratuit avec Thomas Evrat, coach sportif à domicile à Brignais et dans le sud-ouest lyonnais. 06 27 14 24 53.",
     contact_body, "contact.html", None, [("contact.html", "Contact")]),
    ("mentions-legales.html", "Mentions légales | Thomas Evrat, coach sportif à domicile",
     "Mentions légales du site de Thomas Evrat, coach sportif à domicile (E.I. EVRAT THOMAS, SIRET 833 753 098 00023, SAP833753098).",
     legal_body, "", None, [("mentions-legales.html", "Mentions légales")]),
]


# ---------- pages villes / conseils ----------
def city_body(c):
    near = "".join(f'<li>{n}</li>' for n in c["near"])
    return f"""
<section class="page-hero">
  <div class="wrap split">
    <div>
      {eyebrow(c["name"] + " · À domicile")}
      <h1 class="display xl">Coach sportif à domicile <span>à {c["name"]}</span></h1>
      <p class="hero-lead">{c["intro"]}</p>
      <div class="actions">{btn("Réserver votre bilan de forme")}<a class="btn btn-ghost" href="{TEL_HREF}">{TEL}</a></div>
      <p class="rating"><a href="{AVIS_HREF}"{AVIS_ATTR}>{stars()} 5/5 · Avis Google</a></p>
    </div>
    <figure class="photo"><img src="img/coaching-gainage-a-domicile.jpg" alt="Séance de coaching sportif à domicile à {c['name']}" width="1400" height="1085" fetchpriority="high"></figure>
  </div>
</section>

<section class="section" aria-labelledby="c1">
  <div class="wrap split top">
    <div>
      {eyebrow("Votre coaching à " + c["name"])}
      <h2 class="display" id="c1">Un coach diplômé, <span>chez vous</span></h2>
      <p>{c["focus"]}</p>
      <p>Coach depuis 2017, diplômé BPJEPS et certifié Pilates, je suis spécialisé dans le sport santé et bien-être. Mon approche est humaine, ludique et structurée : progresser à votre rythme, sans pression et sans vous dégoûter du sport.</p>
      <a class="more-link" href="votre-coach.html">Découvrir mon approche {ic(I['arrow'],14)}</a>
    </div>
    <div class="ptiles">{presta_teaser()}</div>
  </div>
</section>

<section class="section" aria-labelledby="c2">
  <div class="wrap split top">
    <div>
      {eyebrow("Tarifs à " + c["name"])}
      <h2 class="display" id="c2">Dès 32€ <span>la séance</span></h2>
      <p class="lead">Déplacement à {c["name"]} inclus. Avec l'avance immédiate du crédit d'impôt, vous ne payez que la moitié du prix, sans attendre votre déclaration.</p>
      <a class="btn btn-ghost" href="tarifs.html">Voir les formules</a>
    </div>
    <ul class="ptease">{price_teaser()}</ul>
  </div>
</section>

{review_block()}

<section class="section" aria-labelledby="c3">
  <div class="wrap zones">
    <div>
      {eyebrow("Autour de " + c["name"])}
      <h2 class="display" id="c3">J'interviens aussi <span>à côté de chez vous</span></h2>
      <p class="lead">Je me déplace chez vous dans tout le sud-ouest lyonnais, autour de Brignais.</p>
    </div>
    <ul class="tags">{near}<li class="more"><a href="contact.html#zones">Toutes les communes</a></li></ul>
  </div>
</section>

<section class="section" aria-labelledby="c4">
  <div class="wrap">
    {eyebrow("Le Mag · Conseils de coach")}
    <h2 class="display sm" id="c4">Mes conseils pour <span>bien démarrer</span></h2>
    <div class="arts" style="margin-top:32px">{"".join(art_card(x) for x in city_articles(c))}</div>
    <p style="margin-top:24px"><a class="more-link" href="blog.html">Tous les articles du Mag {ic(I['arrow'],14)}</a></p>
  </div>
</section>
{cta_band()}
"""

conseils_body = f"""
<section class="page-hero">
  <div class="wrap">
    {eyebrow("Le Mag · Conseils de coach")}
    <h1 class="display xl">Le Mag <span>sport & santé</span></h1>
    <p class="hero-lead">Reprise du sport, mal de dos, perte de poids : mes conseils de coach sportif à domicile pour bouger mieux et durablement.</p>
  </div>
</section>
<section class="section" aria-label="Articles">
  <div class="wrap arts">{"".join(art_card(a) for a in ARTICLES)}</div>
</section>
{cta_band()}
"""

def fr_date(d):
    y, m, j = d.split("-")
    mois = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"][int(m) - 1]
    return f"{int(j)}{'er' if j == '01' else ''} {mois} {y}"
def article_body(a):
    others = related(a)
    return f"""
<article class="post">
  <header class="wrap narrow post-head">
    {eyebrow(a['cat'] + " · " + str(a['min']) + " min de lecture")}
    <h1 class="display xl">{a['title']}</h1>
    <p class="post-by"><img src="img/thomas-evrat-coach-sportif-portrait.jpg" alt="Thomas Evrat" width="44" height="44"><span>Par <a href="votre-coach.html">Thomas Evrat</a>, coach sportif à domicile · <time datetime="{a['date']}">{fr_date(a['date'])}</time></span></p>
  </header>
  <figure class="wrap narrow post-img"><img src="img/{a['img']}" alt="{a['alt']}" width="1092" height="1120" fetchpriority="high"></figure>
  <div class="wrap narrow prose">{a['body']}
    <div class="post-cta">
      <h2>Envie d'être accompagné chez vous ?</h2>
      <p>Réservez votre bilan de forme gratuit : 30 minutes pour faire le point sur vos objectifs et construire votre programme.</p>
      <p class="post-zones">Coaching sportif à domicile à {", ".join(f'<a href="{c["slug"]}.html">{c["name"]}</a>' for c in CITIES)} et dans tout le sud-ouest lyonnais.</p>
      {btn("Réserver votre bilan de forme")}
    </div>
  </div>
</article>
<section class="section" aria-labelledby="more-t">
  <div class="wrap">
    <h2 class="display sm" id="more-t">À lire <span>aussi</span></h2>
    <div class="arts" style="margin-top:32px">{"".join(art_card(x) for x in others)}</div>
  </div>
</section>
"""

for c in CITIES:
    PAGES.append((c["slug"] + ".html", f"Coach sportif à domicile à {c['name']} | Thomas Evrat, dès 39€",
        f"Coach sportif à domicile à {c['name']} : renforcement, perte de poids, sport santé, Pilates. Diplômé BPJEPS, bilan de forme gratuit, 50% de crédit d'impôt immédiat.",
        city_body(c), "", [{"@context":"https://schema.org","@type":"Service","serviceType":"Coaching sportif à domicile","provider":{"@id":SITE+"/#business"},"areaServed":{"@type":"City","name":c["name"]}}],
        [("contact.html","Zones"),(c["slug"]+".html",c["name"])]))
PAGES.append(("blog.html", "Le Mag : conseils sport & santé d'un coach sportif à domicile | Thomas Evrat",
    "Reprendre le sport après 50 ans, soulager le mal de dos, perdre du poids à la maison : les conseils de Thomas Evrat, coach sportif à domicile dans le sud-ouest lyonnais.",
    conseils_body, "blog.html", None, [("blog.html","Le Mag")]))
for a in ARTICLES:
    PAGES.append((a["slug"] + ".html", (a["title"] + " | Thomas Evrat") if len(a["title"]) <= 45 else a["title"], a["desc"], article_body(a), "blog.html",
        [{"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["desc"],"image":SITE+"/img/"+a["img"],
          "datePublished":a["date"],"dateModified":a["date"],"inLanguage":"fr-FR",
          "author":{"@type":"Person","@id":SITE+"/#thomas","name":"Thomas Evrat","url":SITE+"/votre-coach.html","jobTitle":"Coach sportif à domicile"},"publisher":{"@type":"Organization","name":"Thomas Evrat — Coach sportif à domicile","logo":{"@type":"ImageObject","url":SITE+"/img/logo-evrat-thomas.png"}},"articleSection":"Le Mag",
          "mainEntityOfPage":SITE+"/"+a["slug"]+".html"}],
        [("blog.html","Le Mag"),(a["slug"]+".html",a["title"])]))

PAGES_404 = ("404.html", "Page introuvable | Thomas Evrat, coach sportif à domicile", "Cette page n'existe pas ou a été déplacée.",
  """<section class="page-hero"><div class="wrap" style="text-align:center;padding:60px 0 80px">
  <p class="eyebrow" style="margin:0 auto 18px">Erreur 404</p>
  <h1 class="display xl">Page <span>introuvable</span></h1>
  <p class="hero-lead" style="margin:18px auto 28px;max-width:520px">Cette page n'existe pas ou a été déplacée. Retrouvez l'essentiel ci-dessous.</p>
  <div class="actions" style="justify-content:center"><a class="btn" href="/">Retour à l'accueil</a><a class="btn btn-ghost" href="/contact.html">Réserver mon bilan</a></div>
  </div></section>""", "", None, None)
for slug, title, desc, body, act, ld, crumbs in PAGES + [PAGES_404]:
    html = page(slug, title, desc, reveal(body), act, ld, crumbs)
    open(slug, "w", encoding="utf-8").write(html)
    print("écrit", slug, len(html))

open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
HERO_IMG = {"index.html": "thomas-evrat-coach-sportif-domicile.jpg", "votre-coach.html": "thomas-evrat-coach-exterieur.jpg",
            "prestations.html": "coaching-trx-a-domicile.jpg", "tarifs.html": "thomas-evrat-ballon-kettlebell.jpg", "contact.html": "coaching-gainage-a-domicile.jpg"}
for _a in ARTICLES: HERO_IMG[_a["slug"] + ".html"] = _a["img"]
for _c in CITIES: HERO_IMG[_c["slug"] + ".html"] = "coaching-gainage-a-domicile.jpg"
for _c in CITIES: ART_DATE.setdefault(_c["slug"] + ".html", max(x["date"] for x in city_articles(_c)))
def _u(s):
    loc = f"{SITE}/{'' if s == 'index.html' else s}"
    pr = '1.0' if s == 'index.html' else '0.9' if s in ('tarifs.html','prestations.html','contact.html','votre-coach.html') else '0.7'
    im = f"<image:image><image:loc>{SITE}/img/{HERO_IMG[s]}</image:loc></image:image>" if s in HERO_IMG else ""
    return f"  <url><loc>{loc}</loc><lastmod>{max(ART_DATE.get(s, '2026-12-08'), '2026-12-08') if s != 'blog.html' else max(max(x["date"] for x in ARTICLES), '2026-12-08')}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority>{im}</url>\n"
urls = "".join(_u(s) for s, *_ in PAGES if s != "mentions-legales.html")
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n{urls}</urlset>\n')
open("site.webmanifest", "w").write(json.dumps({"name": "Thomas Evrat — Coach sportif à domicile", "short_name": "Evrat Coach", "start_url": "/", "display": "standalone",
    "background_color": "#0A0A0A", "theme_color": "#0B0B0B", "lang": "fr", "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False))
open("llms.txt", "w").write(f"""# Thomas Evrat — Coach sportif à domicile (E.I. EVRAT THOMAS)

> Coach sportif diplômé BPJEPS et certifié Pilates, en activité depuis 2017. Séances exclusivement à domicile à Brignais et dans le sud-ouest lyonnais (Chaponost, Saint-Genis-Laval, Oullins, Sainte-Foy-lès-Lyon, Francheville…). Service à la personne : 50 % d'avance immédiate du crédit d'impôt.

- Forfait mensuel : 280 € / mois, 2 séances par semaine (soit 32 € la séance après crédit d'impôt), engagement 6 mois
- Séance individuelle : 39 € · séance en couple : 49 € (après crédit d'impôt)
- Bilan de forme gratuit de 30 minutes : {CAL}
- Téléphone : {TEL} · E-mail : {MAIL}

## Pages
- [Accueil]({SITE}/)
- [Votre coach]({SITE}/votre-coach.html)
- [Prestations]({SITE}/prestations.html)
- [Tarifs]({SITE}/tarifs.html)
- [Contact et bilan gratuit]({SITE}/contact.html)
- [Le Mag]({SITE}/blog.html)

## Le Mag (articles)
""" + "".join(f"- [{a['title']}]({SITE}/{a['slug']}.html) : {a['desc']}\n" for a in ARTICLES))
open("favicon.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="4" fill="#0B0B0B"/><path d="M16 27s-10-6-10-14a5.5 5.5 0 0 1 10-3.2A5.5 5.5 0 0 1 26 13c0 8-10 14-10 14z" fill="#B8261D"/><path d="M8 16h5l1.5-3 2.5 6 1.5-3H24" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>')

# ajuste width/height des <img> aux vraies dimensions (évite les décalages de mise en page)
import re
from PIL import Image as _Im
for slug, *_ in PAGES + [PAGES_404]:
    h = open(slug, encoding="utf-8").read()
    def fix(m):
        src = m.group(1)
        w, hh = _Im.open(src).size
        return re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{hh}"', m.group(0))
    h = re.sub(r'<img src="(img/[^"]+)"[^>]*>', fix, h)
    h = re.sub(r'(<img src="img/([^"]+)\.jpg"[^>]*>)', r'<picture><source srcset="img/\2.webp" type="image/webp">\1</picture>', h)
    open(slug, "w", encoding="utf-8").write(h)
