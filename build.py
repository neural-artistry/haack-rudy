# -*- coding: utf-8 -*-
"""Générateur du site EI Haack Rudy — lance `python build.py` pour régénérer les pages.

Modifier SITE ci-dessous avec le vrai nom de domaine avant mise en ligne.
"""
import json, os, re, datetime

SITE = "https://www.haack-rudy.fr"
OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()

BIZ = {
    "name": "EI Haack Rudy",
    "short": "Haack Rudy",
    "tagline": "Plaquiste – Jointeur – Peintre",
    "phone_disp": "06 74 77 61 06",
    "phone_int": "+33674776106",
    "email": "geradrudy@gmail.com",
    "street": "27 Les Maisons Vieilles",
    "cp": "38770",
    "city": "La Motte-d'Aveillans",
    "siren": "947989489",
    "naf": "43.31Z",
    "facebook": "https://www.facebook.com/61587500090680/",
    "lat": 44.9606, "lon": 5.7408,
}

# ---------------------------------------------------------------- Zone d'intervention
PLATEAU = ["La Motte-d'Aveillans", "La Mure", "Susville", "Notre-Dame-de-Vaulx", "Saint-Honoré",
           "Pierre-Châtel", "La Motte-Saint-Martin", "Mayres-Savel", "Prunières", "Saint-Théoffrey",
           "Cholonge", "Villard-Saint-Christophe", "Nantes-en-Ratier", "Sousville", "Siévoz",
           "Ponsonnas", "Marcieu", "Saint-Arey", "Monteynard"]
SUD_GRE = ["Vizille", "Vif", "Jarrie", "Champ-sur-Drac", "Notre-Dame-de-Mésage", "Saint-Georges-de-Commiers",
           "Le Pont-de-Claix", "Échirolles", "Claix", "Varces-Allières-et-Risset", "Eybens",
           "Brié-et-Angonnes", "Saint-Martin-d'Hères", "Seyssins", "Saint-Paul-de-Varces", "Grenoble"]

CITIES = [
    dict(slug="la-mure", name="La Mure", cp="38350", zone="plateau",
         when="à quelques minutes de notre base de La Motte-d'Aveillans",
         ctx="Capitale du plateau Matheysin, La Mure concentre un bâti très varié : maisons de ville anciennes du centre, pavillons des années 70-80 et logements de l'ancienne époque minière. À près de 900 m d'altitude, les hivers y sont rigoureux : un doublage isolant bien posé et des cloisons soignées font une vraie différence sur le confort et la facture de chauffage.",
         jobs=["doublage isolant des murs froids en maison de ville", "création de cloisons pour redécouper un étage", "rénovation complète peinture d'appartement avant location ou vente"]),
    dict(slug="la-motte-d-aveillans", name="La Motte-d'Aveillans", cp="38770", zone="plateau",
         when="c'est ici que l'entreprise est installée",
         ctx="Commune de l'ancien bassin minier du plateau Matheysin, La Motte-d'Aveillans compte de nombreuses maisons de caractère et anciennes maisons de mineurs à remettre au goût du jour. C'est notre commune : nous intervenons rapidement pour les petits comme pour les gros chantiers.",
         jobs=["rénovation intérieure de maisons anciennes", "aménagement de combles", "reprise de fissures et peinture des pièces de vie"]),
    dict(slug="susville", name="Susville", cp="38350", zone="plateau",
         when="voisine directe de La Mure, sur le plateau Matheysin",
         ctx="Entre La Mure et La Motte-d'Aveillans, Susville mêle maisons anciennes et constructions plus récentes. Les demandes y portent souvent sur l'isolation intérieure et le rafraîchissement complet des intérieurs.",
         jobs=["doublage et isolation par l'intérieur", "faux plafonds et plafonds suspendus", "peinture intérieure complète"]),
    dict(slug="vizille", name="Vizille", cp="38220", zone="sud",
         when="à l'entrée de l'agglomération sud de Grenoble, au pied de la Rampe de Laffrey",
         ctx="Connue pour son Domaine et le Musée de la Révolution française, Vizille possède un centre ancien aux murs épais et des quartiers pavillonnaires plus récents. Nous y réalisons aussi bien des reprises de plâtrerie dans l'ancien que des aménagements complets dans le neuf.",
         jobs=["reprise de murs et plafonds anciens", "création de cloisons et de placards intégrés", "peinture d'appartements et de cages d'escalier"]),
    dict(slug="vif", name="Vif", cp="38450", zone="sud",
         when="au sud de l'agglomération grenobloise, entre Drac et Vercors",
         ctx="Commune résidentielle en plein essor au sud de Grenoble, Vif compte de nombreuses maisons individuelles et constructions récentes. Les projets les plus fréquents : finitions de maisons neuves (bandes, joints, peinture) et aménagement de sous-sols ou de combles.",
         jobs=["bandes et joints de finition après pose de placo", "aménagement de sous-sol en pièce de vie", "peinture de maison neuve"]),
    dict(slug="jarrie", name="Jarrie", cp="38560", zone="sud",
         when="entre Vizille et Échirolles, dans l'agglomération sud de Grenoble",
         ctx="Jarrie et ses hameaux (Basse-Jarrie, Haute-Jarrie) offrent un habitat majoritairement pavillonnaire. Nous y intervenons pour les rénovations intérieures, les extensions à aménager et les remises en peinture complètes.",
         jobs=["aménagement d'extension ou de garage", "cloisons et isolation phonique", "remise en peinture complète"]),
    dict(slug="echirolles", name="Échirolles", cp="38130", zone="sud",
         when="au cœur de l'agglomération sud de Grenoble",
         ctx="Deuxième ville de l'agglomération grenobloise, Échirolles compte de nombreux appartements en copropriété et maisons de ville. Nous y réalisons des rénovations d'appartements, des redistributions de pièces et des chantiers de peinture, avec une attention particulière à la propreté en milieu occupé.",
         jobs=["rénovation d'appartement en copropriété", "redistribution de pièces par cloisons", "peinture murs et plafonds en milieu occupé"]),
    dict(slug="le-pont-de-claix", name="Le Pont-de-Claix", cp="38800", zone="sud",
         when="au sud de Grenoble, sur les rives du Drac",
         ctx="Le Pont-de-Claix associe immeubles, maisons de ville et quartiers pavillonnaires. Nous y intervenons pour la plâtrerie, les finitions bandes et joints et la peinture, que ce soit pour des particuliers, des propriétaires bailleurs ou des syndics.",
         jobs=["rafraîchissement d'appartement entre deux locataires", "faux plafonds et coffrages", "reprise de fissures et peinture"]),
]

# ---------------------------------------------------------------- Icônes
ICO = {
 "plaque": '<svg viewBox="0 0 32 32" fill="none" stroke="#5fd0e6" stroke-width="2"><rect x="5" y="4" width="10" height="24" rx="1"/><rect x="17" y="4" width="10" height="24" rx="1"/><path d="M8 9h4M20 9h4"/></svg>',
 "joint": '<svg viewBox="0 0 32 32" fill="none" stroke="#5fd0e6" stroke-width="2"><path d="M4 22l14-14 6 6-14 14H4z"/><path d="M20 6l2-2 6 6-2 2"/><path d="M4 28h24" stroke-dasharray="3 3"/></svg>',
 "rouleau": '<svg viewBox="0 0 32 32" fill="none" stroke="#5fd0e6" stroke-width="2"><rect x="4" y="4" width="20" height="8" rx="2"/><path d="M24 8h4v8H16v4"/><rect x="14" y="20" width="4" height="9" rx="1"/></svg>',
 "maison": '<svg viewBox="0 0 32 32" fill="none" stroke="#5fd0e6" stroke-width="2"><path d="M4 15L16 5l12 10"/><path d="M7 13v14h18V13"/><path d="M13 27v-8h6v8"/></svg>',
}

# ---------------------------------------------------------------- Services
SERVICES = [
 dict(slug="plaquiste-isolation", ico="plaque", nav="Plaquiste",
      title="Plaquiste & isolation intérieure",
      h1="Plaquiste sur le plateau Matheysin et le sud de Grenoble",
      meta="Plaquiste à La Mure, La Motte-d'Aveillans, Vizille, Vif : pose de placo, cloisons, doublage isolant, faux plafonds, combles. EI Haack Rudy – 06 74 77 61 06.",
      short="Cloisons, doublages isolants, faux plafonds, aménagement de combles et de sous-sols en plaques de plâtre.",
      answer="EI Haack Rudy est plaquiste à La Motte-d'Aveillans (38770). L'entreprise pose plaques de plâtre (placo), cloisons, doublages isolants et faux plafonds pour particuliers et professionnels sur le plateau Matheysin (La Mure, Susville…) et le sud de l'agglomération grenobloise (Vizille, Vif, Jarrie, Échirolles…).",
      items=["Cloisons de distribution sur ossature métallique", "Doublage des murs avec isolant (laine minérale, polystyrène…)", "Faux plafonds et plafonds suspendus, isolation sous rampants", "Aménagement de combles et de sous-sols", "Coffrages, soffites, habillages de gaines et niches", "Plaques adaptées : hydrofuges (salle de bain), phoniques, coupe-feu"],
      body="""<h2>Pourquoi faire appel à un plaquiste sur le plateau Matheysin ?</h2>
<p>Sur le plateau, entre 800 et 1 000 m d'altitude, les hivers sont longs et froids. Beaucoup de maisons anciennes – notamment dans l'ancien bassin minier – ont des murs épais mais mal isolés. Un <strong>doublage isolant posé dans les règles</strong> (continuité de l'isolant, traitement des ponts thermiques, pare-vapeur bien posé) améliore immédiatement le confort et réduit la facture de chauffage.</p>
<h2>Ce que comprend une prestation de plaquisterie</h2>
<p>Chaque chantier commence par une visite et un métré précis. Nous choisissons ensuite le système adapté (ossature métallique, contre-cloison collée, plafond suspendu), le type de plaque (standard, hydrofuge, phonique, haute dureté) et l'isolant. La pose est suivie des <a href="joints-bandes.html">bandes et joints</a> puis, si vous le souhaitez, de la <a href="peinture-interieure.html">peinture</a> : un seul interlocuteur du gros œuvre intérieur jusqu'à la finition.</p>
<h2>Exemples de projets</h2>
<ul><li>Transformer des combles perdus en chambre ou bureau</li><li>Créer une suite parentale en redécoupant un grand volume</li><li>Isoler les murs d'une maison de mineur à La Motte-d'Aveillans ou La Mure</li><li>Aménager un sous-sol en salle de jeux ou studio à Vif ou Jarrie</li></ul>""",
      faq=[("Quel est le délai pour une intervention de plaquiste ?", "Cela dépend du planning et de la taille du chantier. Appelez le 06 74 77 61 06 : une visite est organisée rapidement sur le plateau Matheysin et le sud de Grenoble, puis un devis détaillé vous est remis."),
           ("Faut-il un plaquiste différent pour les joints et la peinture ?", "Non. EI Haack Rudy est plaquiste, jointeur et peintre : la même entreprise réalise la pose des plaques, les bandes et joints puis la peinture."),
           ("Intervenez-vous pour les professionnels ?", "Oui, l'entreprise travaille pour les particuliers comme pour les professionnels (artisans, constructeurs, agences, syndics) sur le plateau Matheysin et le sud de l'agglomération grenobloise.")]),
 dict(slug="joints-bandes", ico="joint", nav="Bandes & joints",
      title="Bandes, joints & enduits",
      h1="Jointeur : bandes, joints et enduits de finition",
      meta="Jointeur plaquiste à La Mure, Vizille, Vif, Échirolles : bandes à joints, enduits, lissage, finitions prêtes à peindre. EI Haack Rudy – 06 74 77 61 06.",
      short="Bandes à joints, enduits de finition et lissage pour des murs et plafonds parfaitement plans, prêts à peindre.",
      answer="EI Haack Rudy réalise les bandes et joints de plaques de plâtre (jointoiement), les enduits et le lissage des murs et plafonds sur le plateau Matheysin et le sud de Grenoble. Ce travail de finition conditionne l'aspect final de la peinture : joints invisibles, angles nets, surfaces planes.",
      items=["Bandes à joints papier ou armées sur plaques de plâtre", "Traitement des angles rentrants et sortants (cornières)", "Enduit de finition et ratissage complet", "Lissage de murs anciens et de plafonds", "Rebouchage, reprise de fissures et rénovation de surfaces", "Finition soignée selon le niveau d'exigence (lumière rasante…)"],
      body="""<h2>Le jointeur, le métier qui fait la différence</h2>
<p>Une cloison bien montée mais mal jointée se voit toute sa vie : surépaisseurs, bandes qui ressortent, fissures aux angles. Le <strong>jointeur</strong> applique les bandes, charge les joints en plusieurs passes, ponce et ratisse pour obtenir une surface uniforme. C'est l'étape qui transforme des plaques de plâtre en murs prêts à peindre.</p>
<h2>Neuf ou rénovation</h2>
<p>Nous intervenons après notre propre pose de <a href="plaquiste-isolation.html">plaques de plâtre</a>, mais aussi en sous-traitance ou en finition de chantiers démarrés par d'autres (constructeurs, auto-construction). En rénovation, nous ratissons et lissons les murs anciens pour effacer les défauts avant la <a href="peinture-interieure.html">peinture</a>.</p>""",
      faq=[("Combien de passes faut-il pour des joints de placo ?", "En règle générale : une passe de collage de bande, puis une à deux passes de recouvrement, suivies d'un ponçage. Le nombre exact dépend du niveau de finition souhaité et de l'éclairage des pièces."),
           ("Pouvez-vous faire uniquement les bandes et joints ?", "Oui. Si vous avez posé vos plaques vous-même ou fait appel à un autre artisan, EI Haack Rudy peut intervenir uniquement pour les bandes, joints et enduits.")]),
 dict(slug="peinture-interieure", ico="rouleau", nav="Peinture",
      title="Peinture intérieure",
      h1="Peintre en bâtiment sur le plateau Matheysin et le sud de Grenoble",
      meta="Peintre en bâtiment à La Mure, La Motte-d'Aveillans, Vizille, Vif, Jarrie : peinture murs, plafonds, boiseries, préparation des supports. EI Haack Rudy – 06 74 77 61 06.",
      short="Préparation des supports, peinture des murs, plafonds et boiseries, finitions mates, velours ou satinées.",
      answer="EI Haack Rudy est peintre en bâtiment à La Motte-d'Aveillans (Isère). L'entreprise réalise la peinture intérieure des murs, plafonds et boiseries – avec préparation complète des supports – pour maisons, appartements et locaux professionnels du plateau Matheysin et du sud de l'agglomération grenobloise.",
      items=["Préparation : lessivage, rebouchage, ponçage, impression", "Peinture des murs et plafonds (mat, velours, satiné)", "Peinture des boiseries, portes et radiateurs", "Pièces humides : peintures adaptées cuisine et salle de bain", "Rafraîchissement d'appartements avant vente ou location", "Conseil couleurs et choix des finitions"],
      body="""<h2>Une peinture qui dure commence par la préparation</h2>
<p>80 % de la qualité d'une peinture se joue avant le premier coup de rouleau. Nous protégeons sols et mobilier, rebouchons et poncions, appliquons une sous-couche adaptée au support (plaque neuve, plâtre ancien, ancienne peinture glycéro…) puis deux couches de finition. Résultat : une teinte uniforme, sans reprises ni traces.</p>
<h2>Plaquiste ET peintre : un vrai avantage</h2>
<p>Comme nous réalisons aussi la <a href="plaquiste-isolation.html">plâtrerie</a> et les <a href="joints-bandes.html">bandes et joints</a>, nous savons exactement comment les supports ont été préparés. Pas de rejet de responsabilité entre corps de métier, un planning plus court et un seul devis.</p>""",
      faq=[("Quelle finition choisir : mat, velours ou satiné ?", "Le mat masque les défauts et convient aux plafonds et pièces de vie ; le velours est un bon compromis lessivable pour les chambres et séjours ; le satiné résiste mieux à l'humidité et aux frottements (cuisine, salle de bain, couloirs)."),
           ("Travaillez-vous en logement occupé ?", "Oui. Les meubles sont regroupés et protégés, les sols bâchés, et le chantier est nettoyé chaque jour pour limiter la gêne.")]),
 dict(slug="renovation-interieure", ico="maison", nav="Rénovation",
      title="Rénovation intérieure complète",
      h1="Rénovation intérieure clé en main, du placo à la peinture",
      meta="Rénovation intérieure à La Mure, La Motte-d'Aveillans, Vizille, Vif : redistribution, isolation, plâtrerie, joints et peinture avec un seul artisan. EI Haack Rudy.",
      short="Toutes rénovations intérieures : un seul interlocuteur pour réaliser tous vos projets, de la cloison à la dernière couche.",
      answer="EI Haack Rudy prend en charge les rénovations intérieures complètes – redistribution des pièces, isolation, plâtrerie, bandes et joints, peinture – sur le plateau Matheysin et le sud de Grenoble. « Toutes rénovations intérieures, pour réaliser tous vos projets » : c'est la promesse de l'entreprise.",
      items=["Redistribution des pièces et création d'espaces", "Isolation intérieure et confort thermique", "Plâtrerie, faux plafonds, coffrages", "Bandes, joints, enduits et lissage", "Peinture complète des pièces", "Coordination de votre projet, du devis à la réception"],
      body="""<h2>Un seul artisan pour trois métiers</h2>
<p>La plupart des rénovations intérieures enchaînent toujours les mêmes étapes : cloisons et doublages, joints, peinture. En confiant les trois à <strong>EI Haack Rudy</strong>, vous évitez les temps morts entre artisans et vous avez un seul responsable de la qualité finale.</p>
<h2>Comment se déroule votre projet</h2>
<ol class="steps"><li><strong>Prise de contact</strong>Par téléphone ou e-mail : vous décrivez votre projet.</li><li><strong>Visite et métré</strong>Sur place, au plateau Matheysin ou dans le sud grenoblois.</li><li><strong>Devis détaillé</strong>Poste par poste, matériaux précisés.</li><li><strong>Chantier</strong>Protection, réalisation, nettoyage quotidien.</li><li><strong>Réception</strong>Contrôle des finitions ensemble.</li></ol>""",
      faq=[("Faites-vous la plomberie ou l'électricité ?", "Non, EI Haack Rudy est spécialisé en plâtrerie, bandes/joints et peinture. Pour les autres lots, nous pouvons travailler en coordination avec vos artisans."),
           ("Où intervenez-vous pour une rénovation ?", "Sur tout le plateau Matheysin (La Mure, La Motte-d'Aveillans, Susville, Notre-Dame-de-Vaulx…) et dans le sud de l'agglomération grenobloise (Vizille, Vif, Jarrie, Champ-sur-Drac, Échirolles, Le Pont-de-Claix, Claix…).")]),
]

# Titres (<= 60 car.), descriptions (<= 155 car.) et texte de lien de chaque prestation
SEO = {
 "plaquiste-isolation": ("Plaquiste & isolation – La Mure, Vizille, Vif | Haack Rudy",
     "Plaquiste à La Mure, La Motte-d'Aveillans, Vizille, Vif : placo, cloisons, doublage isolant, faux plafonds, combles. ☎ 06 74 77 61 06",
     "Nos travaux de plaquiste"),
 "joints-bandes": ("Bandes et joints placo – La Mure, Vizille | Haack Rudy",
     "Jointeur à La Mure, Vizille, Vif, Échirolles : bandes à joints, enduits, lissage, murs prêts à peindre. ☎ 06 74 77 61 06",
     "Nos bandes et joints"),
 "peinture-interieure": ("Peintre en bâtiment – La Mure, Vizille, Vif | Haack Rudy",
     "Peintre en bâtiment à La Mure, Vizille, Vif, Jarrie : murs, plafonds, boiseries, préparation des supports. ☎ 06 74 77 61 06",
     "Nos travaux de peinture"),
 "renovation-interieure": ("Rénovation intérieure – Matheysin, Grenoble sud | Haack Rudy",
     "Rénovation intérieure à La Mure, Vizille, Vif : cloisons, isolation, joints et peinture avec un seul artisan. ☎ 06 74 77 61 06",
     "Nos rénovations intérieures"),
}

HOME_FAQ = [
 ("Qui est EI Haack Rudy ?", "EI Haack Rudy est une entreprise individuelle de plâtrerie, bandes/joints et peinture installée au 27 Les Maisons Vieilles, 38770 La Motte-d'Aveillans (Isère). SIREN 947 989 489, code APE 43.31Z (travaux de plâtrerie)."),
 ("Quelle est la zone d'intervention ?", "Le plateau Matheysin (La Mure, La Motte-d'Aveillans, Susville, Saint-Honoré, Pierre-Châtel, Notre-Dame-de-Vaulx…) et le sud de l'agglomération grenobloise (Vizille, Vif, Jarrie, Champ-sur-Drac, Échirolles, Le Pont-de-Claix, Claix, Varces…)."),
 ("Quels travaux réalisez-vous ?", "Pose de plaques de plâtre (cloisons, doublages isolants, faux plafonds, combles), bandes et joints, enduits et lissage, peinture intérieure et rénovation intérieure complète."),
 ("Comment obtenir un devis ?", "Appelez le 06 74 77 61 06 ou écrivez à geradrudy@gmail.com en décrivant votre projet et votre commune. Une visite est organisée pour établir un devis détaillé."),
 ("Travaillez-vous pour les particuliers et les professionnels ?", "Oui, pour les particuliers, propriétaires bailleurs, syndics et professionnels du bâtiment."),
]

# ---------------------------------------------------------------- Gabarit
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

BIZ_ID = SITE + "/#entreprise"

def business_schema():
    areas = [{"@type": "City", "name": c} for c in PLATEAU + SUD_GRE]
    return {
        "@type": ["HousePainter", "HomeAndConstructionBusiness"],
        "@id": BIZ_ID,
        "name": BIZ["name"],
        "alternateName": ["Haack Rudy", "Haack Rudy plaquiste", "Haack Rudy peintre"],
        "description": "Plaquiste, jointeur et peintre à La Motte-d'Aveillans : plaques de plâtre, isolation intérieure, bandes et joints, peinture et rénovation intérieure sur le plateau Matheysin et le sud de Grenoble.",
        "url": SITE + "/",
        "logo": SITE + "/assets/logo.svg",
        "image": SITE + "/assets/og-image.png",
        "telephone": BIZ["phone_int"],
        "email": BIZ["email"],
        "address": {"@type": "PostalAddress", "streetAddress": BIZ["street"], "postalCode": BIZ["cp"],
                    "addressLocality": BIZ["city"], "addressRegion": "Auvergne-Rhône-Alpes", "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": BIZ["lat"], "longitude": BIZ["lon"]},
        "hasMap": "https://www.google.com/maps/search/?api=1&query=" + "27+Les+Maisons+Vieilles+38770+La+Motte-d%27Aveillans",
        "areaServed": areas,
        "identifier": [{"@type": "PropertyValue", "propertyID": "SIREN", "value": BIZ["siren"]},
                       {"@type": "PropertyValue", "propertyID": "NAF/APE", "value": BIZ["naf"]}],
        "knowsAbout": ["Plaques de plâtre", "Placo", "Cloisons", "Doublage isolant", "Faux plafonds",
                       "Aménagement de combles", "Bandes et joints", "Enduits", "Peinture intérieure", "Rénovation intérieure"],
        "sameAs": [BIZ["facebook"]],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Prestations",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["title"], "url": f"{SITE}/{s['slug']}.html"}} for s in SERVICES]},
    }

def faq_schema(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def crumbs_schema(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u} for i, (n, u) in enumerate(trail)]}

def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)

NAV = [("Plaquiste", "plaquiste-isolation.html"), ("Bandes & joints", "joints-bandes.html"),
       ("Peinture", "peinture-interieure.html"), ("Rénovation", "renovation-interieure.html"),
       ("Zones", "zone-intervention.html")]

def layout(path, title, desc, main, schemas=(), crumbs=None):
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u == path else ""}>{n}</a>' for n, u in NAV)
    graph = [business_schema(),
             {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": BIZ["name"], "inLanguage": "fr-FR", "publisher": {"@id": BIZ_ID}},
             {"@type": "WebPage", "@id": f"{SITE}/{'' if path == 'index.html' else path}#page", "url": f"{SITE}/{'' if path == 'index.html' else path}",
              "name": title, "description": desc, "isPartOf": {"@id": SITE + "/#site"}, "about": {"@id": BIZ_ID},
              "inLanguage": "fr-FR", "dateModified": TODAY}]
    graph += list(schemas)
    crumb_html = ""
    if crumbs:
        graph.append(crumbs_schema(crumbs))
        parts = [f'<a href="{u or "index.html"}">{esc(n)}</a>' for n, u in crumbs[:-1]] + [esc(crumbs[-1][0])]
        crumb_html = f'<nav class="crumbs wrap" aria-label="Fil d\'Ariane">{" › ".join(parts)}</nav>'
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    canonical = f"{SITE}/" if path == "index.html" else f"{SITE}/{path}"
    zone_links = "".join(f'<li><a href="plaquiste-peintre-{c["slug"]}.html">{esc(c["name"])}</a></li>' for c in CITIES)
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="geo.region" content="FR-38">
<meta name="geo.placename" content="La Motte-d'Aveillans">
<meta name="geo.position" content="{BIZ['lat']};{BIZ['lon']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{BIZ['name']}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/assets/og-image.png">
<meta name="theme-color" content="#16171b">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/anton-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/fira-sans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/fira-sans-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/fira-sans-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
 <div class="wrap">
  <a class="brand" href="index.html" aria-label="Accueil Haack Rudy">
   <img src="assets/logo.svg" alt="" width="52" height="52">
   <span><b>Haack Rudy</b> <small>Plaquiste · Jointeur · Peintre</small></span>
  </a>
  <button class="burger" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav class="nav" id="menu" aria-label="Navigation principale">{nav}<a class="btn" href="contact.html">Devis</a></nav>
 </div>
</header>
{crumb_html}
<main id="contenu">
{main}
</main>
<footer>
 <div class="wrap">
  <div class="cols">
   <div>
    <a class="brand" href="index.html" aria-label="Accueil Haack Rudy"><img src="assets/logo.svg" alt="" width="52" height="52"><span><b>Haack Rudy</b> <small>Plaquiste · Jointeur · Peintre</small></span></a>
    <p style="color:#a8abb1;margin-top:14px">Toutes rénovations intérieures, pour réaliser tous vos projets sur le plateau Matheysin et le sud de Grenoble.</p>
   </div>
   <div><h3>Prestations</h3><ul>{"".join(f'<li><a href="{s["slug"]}.html">{esc(s["title"])}</a></li>' for s in SERVICES)}</ul></div>
   <div><h3>Secteurs</h3><ul>{zone_links}<li><a href="zone-intervention.html">Toutes les communes</a></li></ul></div>
   <div><h3>Contact</h3>
    <address><strong>{BIZ['name']}</strong><br>{BIZ['street']}<br>{BIZ['cp']} {BIZ['city']}<br>
    <a href="tel:{BIZ['phone_int']}">{BIZ['phone_disp']}</a><br>
    <a href="mailto:{BIZ['email']}">{BIZ['email']}</a><br>
    <a href="{BIZ['facebook']}" rel="noopener" target="_blank">Facebook</a></address>
   </div>
  </div>
  <div class="legal"><span>© {datetime.date.today().year} {BIZ['name']} · SIREN {BIZ['siren'][:3]} {BIZ['siren'][3:6]} {BIZ['siren'][6:]} · APE {BIZ['naf']}</span><a href="mentions-legales.html">Mentions légales</a></div>
 </div>
</footer>
<div class="callbar"><a href="tel:{BIZ['phone_int']}">📞 Appeler</a><a href="contact.html">Demander un devis</a></div>
<script>
const b=document.querySelector('.burger'),m=document.getElementById('menu');
b.addEventListener('click',()=>{{const o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
</script>
</body>
</html>
"""

def cta_band(where="sur le plateau Matheysin et le sud de Grenoble"):
    return f"""<section><div class="wrap"><div class="cta-band">
<div><h2>Un projet {esc(where)} ?</h2><p>Décrivez vos travaux : visite sur place puis devis détaillé.</p></div>
<div style="display:grid;gap:12px;justify-items:start"><a class="phone-big" href="tel:{BIZ['phone_int']}">{BIZ['phone_disp']}</a><a class="btn" href="contact.html">Demander un devis</a></div>
</div></div></section>"""

def facts():
    return f"""<dl class="facts">
<div><dt>Entreprise</dt><dd>{BIZ['name']} (entreprise individuelle)</dd></div>
<div><dt>Métiers</dt><dd>Plaquiste · Jointeur · Peintre</dd></div>
<div><dt>Siège</dt><dd>{BIZ['cp']} {BIZ['city']}</dd></div>
<div><dt>Zone</dt><dd>Plateau Matheysin &amp; sud de Grenoble</dd></div>
<div><dt>Téléphone</dt><dd><a href="tel:{BIZ['phone_int']}">{BIZ['phone_disp']}</a></dd></div>
<div><dt>SIREN · APE</dt><dd>{BIZ['siren']} · {BIZ['naf']}</dd></div>
</dl>"""

def zones_html(light=False):
    city_slugs = {c["name"]: c["slug"] for c in CITIES}
    def li(n):
        if n in city_slugs:
            return f'<li><a class="key" href="plaquiste-peintre-{city_slugs[n]}.html">{esc(n)}</a></li>'
        return f"<li><span>{esc(n)}</span></li>"
    return f"""<div class="grid g2">
<div><h3>Plateau Matheysin</h3><ul class="zones">{"".join(li(n) for n in PLATEAU)}</ul></div>
<div><h3>Sud de l'agglomération grenobloise</h3><ul class="zones">{"".join(li(n) for n in SUD_GRE)}</ul></div>
</div>"""

# ---------------------------------------------------------------- Pages
pages = {}

# Accueil
cards = "".join(f"""<article class="card"><div class="ico">{ICO[s['ico']]}</div><h3>{esc(s['title'])}</h3><p>{esc(s['short'])}</p><a class="more" href="{s['slug']}.html">{SEO[s['slug']][2]} →</a></article>""" for s in SERVICES)
home = f"""
<section class="hero"><div class="wrap">
 <div>
  <span class="kicker">La Motte-d'Aveillans · Plateau Matheysin · Sud Grenoble</span>
  <h1>Plaquiste, jointeur &amp; peintre sur le plateau Matheysin</h1>
  <p class="lead">Cloisons, doublages isolants, faux plafonds, bandes et joints, peinture intérieure : <strong>toutes rénovations intérieures</strong> pour réaliser tous vos projets, de La Mure à Vizille, Vif et Échirolles.</p>
  <div class="cta-row"><a class="btn" href="tel:{BIZ['phone_int']}">Appeler le {BIZ['phone_disp']}</a><a class="btn ghost" href="contact.html">Demander un devis</a></div>
  <ul class="trust"><li>Un seul artisan, 3 métiers</li><li>Particuliers &amp; professionnels</li><li>Basé à La Motte-d'Aveillans</li></ul>
 </div>
 <div class="hero-art">
  <div class="bizcard" role="img" aria-label="Carte de visite de Haack Rudy, plaquiste jointeur peintre">
   <img class="bc-logo" src="assets/logo.svg" alt="" width="150" height="150">
   <p class="bc-name">Haack Rudy</p>
   <p class="bc-phone">0674776106</p>
   <p class="bc-trades">Plaquiste - Jointeur - Peintre</p>
   <p class="bc-contact">{BIZ['email']}<br>27 les maisons vieilles 38770 la motte d'aveillans</p>
   <p class="bc-tag">Toutes rénovations intérieures pour réaliser tous vos projets</p>
  </div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><span class="kicker">Prestations</span><h2>Du placo à la dernière couche de peinture</h2>
 <p>Un seul interlocuteur pour l'ensemble de vos travaux intérieurs : moins de délais, moins d'intermédiaires, une seule responsabilité sur le résultat final.</p></div>
 <div class="grid g4">{cards}</div>
</div></section>

<section class="alt"><div class="wrap grid g2" style="align-items:start">
 <div>
  <span class="kicker">En bref</span><h2>L'artisan de référence pour vos intérieurs sur le plateau Matheysin</h2>
  <div class="answer"><p><strong>EI Haack Rudy</strong> est une entreprise de plâtrerie, bandes/joints et peinture basée à La Motte-d'Aveillans (38770). Elle réalise cloisons, doublages isolants, faux plafonds, aménagement de combles, joints, enduits et peinture intérieure pour particuliers et professionnels, du plateau Matheysin (La Mure, Susville…) au sud de l'agglomération grenobloise (Vizille, Vif, Jarrie, Échirolles, Le Pont-de-Claix).</p></div>
  <p>Installé au cœur du plateau, Rudy Haack connaît les maisons de la région : bâtisses anciennes de l'ex-bassin minier, pavillons des années 70, constructions neuves du sud grenoblois. Chaque projet est traité avec la même exigence : supports préparés, finitions nettes, chantier propre.</p>
 </div>
 <div>{facts()}</div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><span class="kicker">Méthode</span><h2>Comment se passe votre chantier</h2></div>
 <ol class="steps grid g2" style="gap:0 40px">
  <li><strong>Vous appelez ou écrivez</strong>Au 06 74 77 61 06 ou par e-mail, avec quelques photos si possible.</li>
  <li><strong>Visite sur place</strong>Métré, contraintes techniques, choix des matériaux et des finitions.</li>
  <li><strong>Devis détaillé</strong>Chaque poste chiffré clairement : pose, joints, peinture.</li>
  <li><strong>Réalisation &amp; réception</strong>Protection des lieux, nettoyage, contrôle final ensemble.</li>
 </ol>
</div></section>

<section class="light"><div class="wrap">
 <div class="sec-head"><span class="kicker">Zone d'intervention</span><h2>Plateau Matheysin et sud de Grenoble</h2>
 <p>Depuis La Motte-d'Aveillans, nous intervenons dans toutes les communes du plateau Matheysin et du sud de l'agglomération grenobloise.</p></div>
 {zones_html(True)}
 <p style="margin-top:24px"><a href="zone-intervention.html">Voir le détail de la zone d'intervention →</a></p>
</div></section>

<section class="alt"><div class="wrap" style="max-width:860px">
 <div class="sec-head"><span class="kicker">Questions fréquentes</span><h2>Vos questions, nos réponses</h2></div>
 {faq_html(HOME_FAQ)}
</div></section>
{cta_band()}
"""
pages["index.html"] = layout("index.html",
    "Plaquiste peintre Matheysin, La Mure, Vizille | Haack Rudy",
    "Plaquiste, jointeur et peintre à La Motte-d'Aveillans : placo, isolation, joints, peinture à La Mure, Vizille, Vif, Échirolles. ☎ 06 74 77 61 06",
    home, schemas=[faq_schema(HOME_FAQ)])

# Services
for s in SERVICES:
    others = "".join(f'<li><a href="{o["slug"]}.html">{esc(o["title"])}</a></li>' for o in SERVICES if o is not s)
    main = f"""
<section class="page-hero"><div class="wrap grid g2" style="align-items:center">
 <div><span class="kicker">{esc(s['title'])}</span><h1>{esc(s['h1'])}</h1>
 <div class="answer"><p>{esc(s['answer'])}</p></div>
 <div class="cta-row"><a class="btn" href="tel:{BIZ['phone_int']}">📞 {BIZ['phone_disp']}</a><a class="btn ghost" href="contact.html">Demander un devis</a></div></div>
 <div class="card"><div class="ico">{ICO[s['ico']]}</div><h2 style="font-size:22px;margin-top:14px">Prestations</h2><ul>{"".join(f"<li>{esc(i)}</li>" for i in s['items'])}</ul></div>
</div></section>
<section class="light"><div class="wrap prose">{s['body']}</div></section>
<section><div class="wrap">
 <div class="sec-head"><h2>Où intervenons-nous ?</h2><p>{esc(s['title'])} sur le plateau Matheysin et dans le sud de l'agglomération grenobloise.</p></div>
 {zones_html()}
</div></section>
<section class="alt"><div class="wrap" style="max-width:860px">
 <h2>Questions fréquentes</h2>{faq_html(s['faq'])}
 <h3 style="margin-top:36px">Nos autres prestations</h3><ul>{others}</ul>
</div></section>
{cta_band()}"""
    svc = {"@type": "Service", "name": s["title"], "serviceType": s["title"], "description": s["answer"],
           "provider": {"@id": BIZ_ID}, "url": f"{SITE}/{s['slug']}.html",
           "areaServed": [{"@type": "City", "name": c} for c in PLATEAU + SUD_GRE]}
    pages[s["slug"] + ".html"] = layout(s["slug"] + ".html",
        SEO[s["slug"]][0], SEO[s["slug"]][1], main,
        schemas=[svc, faq_schema(s["faq"])], crumbs=[("Accueil", ""), (s["title"], s["slug"] + ".html")])

# Pages villes
for c in CITIES:
    zone_label = "plateau Matheysin" if c["zone"] == "plateau" else "sud de l'agglomération grenobloise"
    neighbours = [x for x in CITIES if x is not c and x["zone"] == c["zone"]][:4]
    nb = "".join(f'<li><a href="plaquiste-peintre-{x["slug"]}.html">{esc(x["name"])}</a></li>' for x in neighbours)
    faq = [(f"Intervenez-vous à {c['name']} ?", f"Oui. EI Haack Rudy, basé à La Motte-d'Aveillans, intervient à {c['name']} ({c['cp']}) – {c['when']} – pour la plâtrerie, les bandes et joints et la peinture intérieure."),
           (f"Comment obtenir un devis de plaquiste ou de peintre à {c['name']} ?", f"Appelez le 06 74 77 61 06 ou écrivez à geradrudy@gmail.com en précisant votre adresse à {c['name']} et la nature des travaux. Une visite est organisée pour établir un devis détaillé.")]
    main = f"""
<section class="page-hero"><div class="wrap">
 <span class="kicker">{esc(c['name'])} ({c['cp']}) · {esc(zone_label)}</span>
 <h1>Plaquiste, jointeur et peintre à {esc(c['name'])}</h1>
 <div class="answer"><p><strong>EI Haack Rudy</strong> intervient à {esc(c['name'])} ({c['cp']}), {esc(c['when'])}, pour la pose de plaques de plâtre, l'isolation intérieure, les bandes et joints et la peinture intérieure. Contact : <a href="tel:{BIZ['phone_int']}">{BIZ['phone_disp']}</a>.</p></div>
 <div class="cta-row"><a class="btn" href="tel:{BIZ['phone_int']}">📞 {BIZ['phone_disp']}</a><a class="btn ghost" href="contact.html">Devis à {esc(c['name'])}</a></div>
</div></section>
<section class="light"><div class="wrap grid g2" style="align-items:start">
 <div class="prose"><h2>Vos travaux intérieurs à {esc(c['name'])}</h2><p>{esc(c['ctx'])}</p>
 <h3>Chantiers typiques à {esc(c['name'])}</h3><ul>{"".join(f"<li>{esc(j[0].upper() + j[1:])}</li>" for j in c['jobs'])}</ul></div>
 <div class="grid">{"".join(f'<a class="card" style="text-decoration:none;display:flex;gap:16px;align-items:center;padding:20px" href="{s["slug"]}.html"><div class="ico">{ICO[s["ico"]]}</div><div><strong style="color:#16171b">{esc(s["title"])}</strong><br><span style="color:#5a5d63;font-size:15px">à {esc(c["name"])}</span></div></a>' for s in SERVICES)}</div>
</div></section>
<section class="alt"><div class="wrap" style="max-width:860px">
 <h2>Questions fréquentes – {esc(c['name'])}</h2>{faq_html(faq)}
 <h3 style="margin-top:36px">Nous intervenons aussi à</h3><ul class="zones">{nb}<li><a href="zone-intervention.html">Toutes les communes</a></li></ul>
</div></section>
{cta_band("à " + c['name'])}"""
    title = f"Plaquiste peintre {c['name']} ({c['cp']}) | Haack Rudy"
    desc = f"Plaquiste, jointeur et peintre à {c['name']} ({c['cp']}) : cloisons, doublage isolant, faux plafonds, joints, peinture. ☎ 06 74 77 61 06"
    slug = f"plaquiste-peintre-{c['slug']}.html"
    pages[slug] = layout(slug, title, desc, main, schemas=[faq_schema(faq)],
        crumbs=[("Accueil", ""), ("Zone d'intervention", "zone-intervention.html"), (c["name"], slug)])

# Zone d'intervention
zmain = f"""
<section class="page-hero"><div class="wrap">
 <span class="kicker">Zone d'intervention</span><h1>Plaquiste et peintre sur le plateau Matheysin et le sud de Grenoble</h1>
 <div class="answer"><p>EI Haack Rudy est basé à La Motte-d'Aveillans (38770) et intervient dans un rayon d'environ 40 km : tout le plateau Matheysin (La Mure, Susville, Notre-Dame-de-Vaulx, Saint-Honoré, Pierre-Châtel…) et le sud de l'agglomération grenobloise (Vizille, Vif, Jarrie, Champ-sur-Drac, Échirolles, Le Pont-de-Claix, Claix, Varces…).</p></div>
</div></section>
<section class="light"><div class="wrap"><h2>Communes desservies</h2>{zones_html(True)}
<p style="margin-top:24px">Votre commune n'apparaît pas ? Appelez le <a href="tel:{BIZ['phone_int']}">{BIZ['phone_disp']}</a> : nous étudions chaque demande.</p></div></section>
<section><div class="wrap"><div class="sec-head"><h2>Pages dédiées par commune</h2></div>
<div class="grid g4">{"".join(f'<a class="card" style="text-decoration:none" href="plaquiste-peintre-{c["slug"]}.html"><h3 style="margin:0">{esc(c["name"])}</h3><p style="margin:.3em 0 0">{c["cp"]} · {"Plateau Matheysin" if c["zone"]=="plateau" else "Sud Grenoble"}</p></a>' for c in CITIES)}</div>
</div></section>
{cta_band()}"""
pages["zone-intervention.html"] = layout("zone-intervention.html",
    "Zone d'intervention : Matheysin, sud Grenoble | Haack Rudy",
    "Plaquiste peintre basé à La Motte-d'Aveillans : interventions à La Mure, Susville, Vizille, Vif, Jarrie, Échirolles, Le Pont-de-Claix et sud grenoblois.",
    zmain, crumbs=[("Accueil", ""), ("Zone d'intervention", "zone-intervention.html")])

# Contact
cmain = f"""
<section class="page-hero"><div class="wrap grid g2" style="align-items:start">
 <div>
  <span class="kicker">Contact & devis</span><h1>Parlons de votre projet</h1>
  <p class="lead">Le plus rapide : un appel. Vous pouvez aussi envoyer votre demande par e-mail, avec quelques photos de la pièce.</p>
  <p><a class="phone-big" href="tel:{BIZ['phone_int']}">{BIZ['phone_disp']}</a></p>
  <p><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
  <address style="font-style:normal">{BIZ['name']}<br>{BIZ['street']}<br>{BIZ['cp']} {BIZ['city']}</address>
  <p><a href="{BIZ['facebook']}" target="_blank" rel="noopener">Suivre Haack Rudy sur Facebook →</a></p>
 </div>
 <form class="quote card" id="quote" action="contact.php" method="post">
  <h2 style="font-size:24px">Demande de devis</h2>
  <div class="row"><label>Nom<input name="nom" required maxlength="80" autocomplete="name"></label><label>Téléphone<input name="tel" type="tel" required maxlength="30" autocomplete="tel"></label></div>
  <div class="row"><label>Commune<input name="commune" required maxlength="80" placeholder="ex. La Mure"></label>
  <label>Type de travaux<select name="type"><option>Plaquiste / isolation</option><option>Bandes &amp; joints</option><option>Peinture intérieure</option><option>Rénovation complète</option><option>Autre</option></select></label></div>
  <label>E-mail <span class="small">(facultatif)</span><input name="email" type="email" maxlength="120" autocomplete="email"></label>
  <label>Votre projet<textarea name="msg" rows="5" maxlength="4000" placeholder="Pièces, surfaces approximatives, délais souhaités…"></textarea></label>
  <div class="hp" aria-hidden="true"><label>Ne pas remplir<input name="site_web" tabindex="-1" autocomplete="off"></label></div>
  <input type="hidden" name="t" value="">
  <button class="btn" type="submit">Envoyer ma demande</button>
  <p class="form-status" role="status" aria-live="polite"></p>
  <p class="small">Votre demande est envoyée directement à Rudy Haack. Elle n'est pas conservée sur le site.</p>
 </form>
</div></section>
<section class="alt"><div class="wrap">{facts()}</div></section>
<script>
(()=>{{const f=document.getElementById('quote'),st=f.querySelector('.form-status'),bt=f.querySelector('button');
f.t.value=Date.now();
const show=(ok,m)=>{{st.textContent=m;st.className='form-status '+(ok?'ok':'err')}};
const q=new URLSearchParams(location.search).get('envoi');
if(q==='ok')show(true,'Merci, votre demande a bien été envoyée. Rudy vous recontacte rapidement.');
if(q==='erreur')show(false,"L'envoi a échoué. Appelez directement le {BIZ['phone_disp']}.");
f.addEventListener('submit',async e=>{{e.preventDefault();bt.disabled=true;bt.textContent='Envoi en cours…';st.textContent='';
try{{const r=await fetch(f.action,{{method:'POST',body:new FormData(f),headers:{{'X-Requested-With':'fetch'}}}});const d=await r.json();
show(d.ok,d.message);if(d.ok){{f.reset();f.t.value=Date.now();bt.textContent='Demande envoyée ✓';return}}}}
catch(_){{show(false,"L'envoi a échoué. Appelez directement le {BIZ['phone_disp']}.")}}
bt.disabled=false;bt.textContent='Envoyer ma demande';}});}})();
</script>"""
pages["contact.html"] = layout("contact.html", "Contact & devis plaquiste peintre | Haack Rudy",
    "Contactez EI Haack Rudy, plaquiste jointeur peintre à La Motte-d'Aveillans : 06 74 77 61 06, geradrudy@gmail.com. Plateau Matheysin et sud Grenoble.",
    cmain, crumbs=[("Accueil", ""), ("Contact", "contact.html")])

# Mentions légales
lmain = f"""
<section class="page-hero"><div class="wrap prose">
<h1>Mentions légales</h1>
<h2>Éditeur du site</h2>
<p>{BIZ['name']} – entreprise individuelle<br>{BIZ['street']}, {BIZ['cp']} {BIZ['city']}<br>SIREN : {BIZ['siren']} – Code APE : {BIZ['naf']} (travaux de plâtrerie)<br>
Téléphone : {BIZ['phone_disp']} – E-mail : {BIZ['email']}<br>Directeur de la publication : Rudy Haack</p>
<h2>Hébergement</h2><p>o2switch, SAS au capital de 100 000 €<br>Chemin des Pardiaux, 63000 Clermont-Ferrand<br>SIRET : 510 909 807 00032 – Téléphone : 04 44 44 60 40<br>Site : www.o2switch.fr</p>
<h2>Assurance professionnelle</h2><p>[À compléter : assureur et zone de couverture de l'assurance décennale, mention obligatoire pour les artisans du bâtiment]</p>
<h2>Données personnelles</h2><p>Les informations saisies dans le formulaire de devis (nom, téléphone, e-mail facultatif, commune, description du projet) sont transmises par e-mail à EI Haack Rudy dans le seul but de répondre à votre demande. Elles ne sont pas enregistrées sur le site et ne sont jamais cédées à des tiers. Vous pouvez exercer vos droits (accès, rectification, suppression) en écrivant à {BIZ['email']}.</p>
<h2>Cookies</h2><p>Ce site n'utilise aucun cookie et ne fait appel à aucun service tiers : les polices de caractères sont hébergées sur le site.</p>
</div></section>"""
pages["mentions-legales.html"] = layout("mentions-legales.html", "Mentions légales | Haack Rudy",
    "Mentions légales du site de EI Haack Rudy, plaquiste jointeur peintre à La Motte-d'Aveillans.", lmain,
    crumbs=[("Accueil", ""), ("Mentions légales", "mentions-legales.html")]).replace('content="index,follow,max-image-preview:large"', 'content="noindex,follow"')

# Page 404
nmain = f"""
<section class="page-hero"><div class="wrap">
 <span class="kicker">Erreur 404</span><h1>Cette page n'existe pas (ou plus)</h1>
 <p class="lead">Le lien est peut-être ancien ou mal saisi. Voici où trouver ce que vous cherchez :</p>
 <h2 style="margin-top:34px">Nos prestations</h2>
 <div class="grid g4">{cards}</div>
 <div class="cta-row" style="margin-top:40px"><a class="btn" href="tel:{BIZ['phone_int']}">Appeler le {BIZ['phone_disp']}</a><a class="btn ghost" href="index.html">Retour à l'accueil</a></div>
</div></section>"""
page404 = layout("404.html", "Page introuvable | Haack Rudy",
    "Cette page n'existe pas. Retrouvez les prestations de plaquiste, jointeur et peintre de Haack Rudy.", nmain)
page404 = page404.replace('content="index,follow,max-image-preview:large"', 'content="noindex,follow"')
page404 = page404.replace('href="index.html"', 'href="/"')
page404 = re.sub(r'(href|src)="(?!https?:|tel:|mailto:|#|/)([^"]+)"', r'\1="/\2"', page404)
pages["404.html"] = page404

# Garde-fous SEO : longueurs des titres et descriptions
for name, html in pages.items():
    t = re.search(r"<title>(.*?)</title>", html).group(1)
    d = re.search(r'<meta name="description" content="(.*?)">', html).group(1)
    t, d = t.replace("&amp;", "&"), d.replace("&amp;", "&")
    if len(t) > 60: print(f"  ⚠ titre trop long ({len(t)}) : {name}")
    if len(d) > 160: print(f"  ⚠ description trop longue ({len(d)}) : {name}")

for name, html in pages.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)

# ---------------------------------------------------------------- SEO / GEO
urls = [p for p in pages if p not in ("mentions-legales.html", "404.html")]
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in urls:
        loc = SITE + "/" + ("" if p == "index.html" else p)
        pr = "1.0" if p == "index.html" else ("0.9" if p.startswith(tuple(s["slug"] for s in SERVICES)) else "0.8")
        f.write(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n")
    f.write("</urlset>\n")

with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"""User-agent: *
Allow: /

# Moteurs de réponse IA : bienvenus (GEO)
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
""")

llms = f"""# {BIZ['name']} – Plaquiste, jointeur et peintre (La Motte-d'Aveillans, Isère)

> {BIZ['name']} est une entreprise individuelle de plâtrerie, bandes/joints et peinture intérieure basée au {BIZ['street']}, {BIZ['cp']} {BIZ['city']} (Isère, France). Elle intervient sur le plateau Matheysin et dans le sud de l'agglomération grenobloise, pour les particuliers et les professionnels.

## Fiche entreprise
- Nom : {BIZ['name']} (gérant : Rudy Haack)
- Métiers : plaquiste, jointeur, peintre en bâtiment – rénovation intérieure
- Adresse : {BIZ['street']}, {BIZ['cp']} {BIZ['city']}, France
- Téléphone : {BIZ['phone_disp']} ({BIZ['phone_int']})
- E-mail : {BIZ['email']}
- SIREN : {BIZ['siren']} – Code APE/NAF : {BIZ['naf']} (travaux de plâtrerie)
- Facebook : {BIZ['facebook']}

## Prestations
""" + "\n".join(f"- [{s['title']}]({SITE}/{s['slug']}.html) : {s['short']}" for s in SERVICES) + f"""

## Zone d'intervention
- Plateau Matheysin : {", ".join(PLATEAU)}
- Sud de l'agglomération grenobloise : {", ".join(SUD_GRE)}

## Pages par commune
""" + "\n".join(f"- [Plaquiste et peintre à {c['name']} ({c['cp']})]({SITE}/plaquiste-peintre-{c['slug']}.html)" for c in CITIES) + f"""

## Contact
- [Contact et demande de devis]({SITE}/contact.html)
"""
with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
    f.write(llms)

print("OK –", len(pages), "pages générées")
