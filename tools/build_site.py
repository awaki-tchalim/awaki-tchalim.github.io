#!/usr/bin/env python3
"""Génère index.html (bilingue) pour le site d'Awaki Tchalim. Usage : build_site.py <dossier du dépôt>"""
import sys, html

OUT = sys.argv[1]
e = html.escape


def t(en, fr, tag="span"):
    return f'<{tag} class="en">{en}</{tag}><{tag} class="fr" lang="fr">{fr}</{tag}>'


def tb(en, fr):  # bloc (paragraphe)
    return t(en, fr, "p")


def stack(items):
    return '<ul class="tags">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


WHAT = [
    ("SaaS back ends", "Back ends SaaS",
     "Modular Laravel architecture: packages reused from one platform to the next, REST APIs documented with Swagger, MySQL schemas that hold up under load.",
     "Architecture Laravel modulaire : des paquets réutilisés d'une plateforme à l'autre, des API REST documentées avec Swagger, des schémas MySQL qui tiennent la charge."),
    ("Payment and banking integrations", "Intégrations de paiement et bancaires",
     "QuickBooks accounting sync, Nuvei and Stripe payments, OneSpan e-signature, National Bank of Canada DPA/PPA files over SFTP, Twilio SMS, MailJet email.",
     "Synchronisation comptable QuickBooks, paiements Nuvei et Stripe, signature électronique OneSpan, fichiers DPA/PPA de la Banque Nationale du Canada par SFTP, SMS Twilio, e-mails MailJet."),
    ("Web and mobile front ends", "Interfaces web et mobiles",
     "Vue.js and Tailwind on the web, Flutter on mobile for the past five years, WordPress and WooCommerce for corporate sites and shops.",
     "Vue.js et Tailwind pour le web, Flutter pour le mobile depuis cinq ans, WordPress et WooCommerce pour les sites d'entreprise et les boutiques."),
    ("Team lead and production", "Encadrement et production",
     "I have led Agile teams of up to seven developers: architecture standards, code review, delivery. I also run what I ship, on Docker and Linux servers.",
     "J'ai encadré des équipes Agile jusqu'à sept développeurs : standards d'architecture, revue de code, livraison. J'exploite aussi ce que je livre, sur Docker et des serveurs Linux."),
]

WORK = [
    dict(name="Again", where=("Latactik Agency, Québec", "Latactik Agency, Québec"), years=("Since 2026", "Depuis 2026"),
         en="A Québec auction marketplace for second-hand items where each sale benefits a partner charity foundation. Live bidding, Stripe payments, shipping labels, a French and English public portal and a full back office.",
         fr="Une place de marché d'encans au Québec pour les objets de seconde main, où chaque vente profite à une fondation partenaire. Enchères en temps réel, paiements Stripe, étiquettes d'expédition, portail public en français et en anglais, back-office complet.",
         role=("Lead developer: REST API, public portal, back office, Docker environment", "Développeur principal : API REST, portail public, back-office, environnement Docker"),
         stack=["Laravel", "Nuxt", "Filament", "Stripe", "Docker"], url="https://again.auction/", host="again.auction"),
    dict(name="ElixioConnect", where=("Latactik Agency, Canada", "Latactik Agency, Canada"), years=("Since 2024", "Depuis 2024"),
         en="A family of SaaS modules shared by several enterprise platforms: QuickBooks sync, Nuvei payments, OneSpan e-signatures, National Bank DPA/PPA banking workflows, an electronic wallet and delivery integrations.",
         fr="Une famille de modules SaaS partagés par plusieurs plateformes d'entreprise : synchronisation QuickBooks, paiements Nuvei, signatures OneSpan, flux bancaires DPA/PPA de la Banque Nationale, portefeuille électronique et intégrations de livraison.",
         role=("Module design and development, back-end integrations", "Conception et développement des modules, intégrations back-end"),
         stack=["Laravel", "Vue.js", "MySQL", "Docker"], url="https://elixiosoft.com/", host="elixiosoft.com"),
    dict(name="GoVPT", where=("Latactik Agency, Québec", "Latactik Agency, Québec"), years=("Since 2024", "Depuis 2024"),
         en="The platform Québec municipalities use to run property sales for unpaid taxes. High volumes, strict financial compliance.",
         fr="La plateforme qu'utilisent les municipalités québécoises pour gérer les ventes d'immeubles pour défaut de paiement de taxes. Gros volumes, conformité financière stricte.",
         role=("Feature development and performance work", "Développement de fonctionnalités et travail sur la performance"),
         stack=["Laravel", "Vue.js", "MySQL", "Docker"], url="https://www.govpt.ca/", host="govpt.ca"),
    dict(name="Novartis PRO, NOA", where=("Observia Group, France", "Observia Group, France"), years=("2023 – 2024", "2023 – 2024"),
         en="E-health platforms that help patients follow their treatment, built for pharmaceutical companies and held to healthcare security requirements.",
         fr="Des plateformes e-santé qui aident les patients à suivre leur traitement, conçues pour des laboratoires pharmaceutiques et soumises aux exigences de sécurité du secteur.",
         role=("Full-stack development, responsive interfaces, back-end optimisation", "Développement full-stack, interfaces responsives, optimisation du back-end"),
         stack=["Laravel", "Vue.js", "Tailwind", "Docker"], url="https://observia-group.com/", host="observia-group.com"),
    dict(name="Kampwise", where=("Latactik Agency, Québec", "Latactik Agency, Québec"), years=("Since 2024", "Depuis 2024"),
         en="A SaaS product for campground operators in Québec: bookings and day-to-day site operations.",
         fr="Un produit SaaS pour les exploitants de campings au Québec : réservations et gestion quotidienne des terrains.",
         role=("Feature development", "Développement de fonctionnalités"),
         stack=["Laravel", "Vue.js", "MySQL"], url=None, host=None),
    dict(name="TALKAG.COM", where=("ITVOG, Togo", "ITVOG, Togo"), years=("2019 – 2024", "2019 – 2024"),
         en="A complete social network, designed and built by the team I led. One of more than thirty platforms we delivered at ITVOG.",
         fr="Un réseau social complet, conçu et développé par l'équipe que je dirigeais. L'une des plus de trente plateformes livrées chez ITVOG.",
         role=("Technical lead, architecture", "Direction technique, architecture"),
         stack=["Laravel", "Slim", "Vue.js", "MySQL"], url=None, host=None),
    dict(name="ARM Mauritius", where=("ARM, Mauritius", "ARM, Maurice"), years=("2019 – 2020", "2019 – 2020"),
         en="More than twelve corporate and e-commerce sites built and maintained, with SEO, ad campaigns and the VPS servers behind them.",
         fr="Plus de douze sites d'entreprise et boutiques en ligne créés et maintenus, avec le référencement, les campagnes publicitaires et les serveurs VPS qui les hébergent.",
         role=("Development, SEO, server administration", "Développement, référencement, administration serveur"),
         stack=["WordPress", "WooCommerce", "PHP", "Twilio"], url=None, host=None),
]

JOBS = [
    dict(dates=("Jul 2024 – today", "Juil. 2024 – aujourd'hui"), role=("Senior Full-Stack Developer", "Développeur full-stack senior"),
         org=("Latactik Agency · Canada, remote", "Latactik Agency · Canada, à distance"),
         en=["Design and build the ElixioConnect modules deployed across several enterprise platforms.",
             "Own the back-end integrations: QuickBooks, Nuvei, OneSpan, and National Bank of Canada DPA/PPA files over SFTP.",
             "Lead the development of Again, a charity auction marketplace: Laravel API, Nuxt portal, Filament back office.",
             "Contribute to GoVPT (municipal tax sales) and Kampwise (campground management)."],
         fr=["Conception et développement des modules ElixioConnect déployés sur plusieurs plateformes d'entreprise.",
             "Responsable des intégrations back-end : QuickBooks, Nuvei, OneSpan et fichiers DPA/PPA de la Banque Nationale du Canada par SFTP.",
             "Développement principal d'Again, place de marché d'encans caritatifs : API Laravel, portail Nuxt, back-office Filament.",
             "Contribution à GoVPT (ventes pour taxes municipales) et à Kampwise (gestion de campings)."]),
    dict(dates=("Nov 2023 – Aug 2024", "Nov. 2023 – août 2024"), role=("Full-Stack Developer", "Développeur full-stack"),
         org=("Observia Group · France, remote", "Observia Group · France, à distance"),
         en=["Built e-health platforms for patient engagement and treatment adherence (Novartis PRO, NOA).",
             "Delivered responsive interfaces and tuned back-end performance for healthcare-grade applications."],
         fr=["Développement de plateformes e-santé d'engagement des patients et d'observance (Novartis PRO, NOA).",
             "Interfaces responsives et optimisation du back-end pour des applications soumises aux exigences du secteur de la santé."]),
    dict(dates=("Aug 2019 – Jul 2024", "Août 2019 – juil. 2024"), role=("Lead Full-Stack Developer", "Lead développeur full-stack"),
         org=("ITVOG · Lomé, Togo", "ITVOG · Lomé, Togo"),
         en=["Led an Agile team of seven developers and set its architecture and code-quality standards.",
             "Delivered more than thirty web platforms and SaaS systems, including the TALKAG.COM social network and several marketplaces.",
             "Ran the Linux production servers and the deployment pipelines."],
         fr=["Direction d'une équipe Agile de sept développeurs, définition des standards d'architecture et de qualité du code.",
             "Livraison de plus de trente plateformes web et systèmes SaaS, dont le réseau social TALKAG.COM et plusieurs places de marché.",
             "Exploitation des serveurs Linux de production et des pipelines de déploiement."]),
    dict(dates=("Nov 2019 – Sep 2020", "Nov. 2019 – sept. 2020"), role=("Full-Stack Developer, part-time", "Développeur full-stack, temps partiel"),
         org=("ARM · Mauritius, remote", "ARM · Maurice, à distance"),
         en=["Built and maintained more than twelve WordPress and WooCommerce sites.",
             "Handled SEO, Google Ads and Facebook Ads campaigns, and VPS administration."],
         fr=["Création et maintenance de plus de douze sites WordPress et WooCommerce.",
             "Référencement, campagnes Google Ads et Facebook Ads, administration des serveurs VPS."]),
    dict(dates=("Mar 2016 – Mar 2019", "Mars 2016 – mars 2019"), role=("Creative Lead and Web Developer", "Responsable création et développeur web"),
         org=("Unicom Africa · Lomé, Togo", "Unicom Africa · Lomé, Togo"),
         en=["Supervised a production team of three developers and two graphic designers.",
             "Delivered more than eleven web platforms and large communication projects."],
         fr=["Supervision d'une équipe de production de trois développeurs et deux graphistes.",
             "Livraison de plus de onze plateformes web et de projets de communication d'envergure."]),
    dict(dates=("Apr 2014 – Feb 2016", "Avr. 2014 – févr. 2016"), role=("Application Developer", "Développeur d'applications"),
         org=("Togo Assistance · Lomé, Togo", "Togo Assistance · Lomé, Togo"),
         en=["Built the company's internal management system, from requirements to deployment, which made day-to-day operations far faster."],
         fr=["Développement du système de gestion interne de l'entreprise, du recueil des besoins au déploiement, avec un net gain de temps sur les opérations courantes."]),
]

STACK = [
    (("Back end", "Back end"), [("Laravel, PHP", ("8 years", "8 ans")), ("Filament, Slim", None), ("REST APIs, Swagger", None), ("MySQL, MariaDB", None), ("Python", None)]),
    (("Front end", "Front end"), [("Vue.js, Nuxt", ("8 years", "8 ans")), ("JavaScript, TypeScript", None), ("Tailwind, Bootstrap", None), ("HTML, CSS", None)]),
    (("Mobile and CMS", "Mobile et CMS"), [("Flutter, Dart", ("5 years", "5 ans")), ("WordPress", None), ("WooCommerce", None)]),
    (("Infrastructure", "Infrastructure"), [("Docker", None), ("Linux servers, VPS", None), ("SFTP, CI pipelines", None)]),
]


def what_html():
    return "".join(f'<div class="what-item"><h3>{t(a, b)}</h3>{tb(c, d)}</div>' for a, b, c, d in WHAT)


def work_html():
    out = []
    for w in WORK:
        link = (f'<a class="work-link" href="{w["url"]}" target="_blank" rel="noopener">{w["host"]} <span aria-hidden="true">↗</span></a>'
                if w["url"] else "")
        out.append(f'''<article class="work-row">
        <div class="work-meta"><span>{t(*w["where"])}</span><span>{t(*w["years"])}</span></div>
        <div class="work-body">
          <h3>{e(w["name"])}</h3>
          {tb(w["en"], w["fr"])}
          <dl class="work-facts"><div><dt>{t("My part", "Mon rôle")}</dt><dd>{t(*w["role"])}</dd></div></dl>
          <div class="work-foot">{stack(w["stack"])}{link}</div>
        </div>
      </article>''')
    return "\n".join(out)


def jobs_html():
    out = []
    for j in JOBS:
        en = "".join(f"<li>{x}</li>" for x in j["en"])
        fr = "".join(f"<li>{x}</li>" for x in j["fr"])
        out.append(f'''<li class="job">
        <div class="job-dates">{t(*j["dates"])}</div>
        <div class="job-body">
          <h3>{t(*j["role"])}</h3>
          <p class="job-org">{t(*j["org"])}</p>
          <ul class="en">{en}</ul><ul class="fr" lang="fr">{fr}</ul>
        </div>
      </li>''')
    return "\n".join(out)


def stack_html():
    out = []
    for (title, items) in STACK:
        lis = "".join(f'<li><span>{e(n)}</span>{"<em>" + t(*y) + "</em>" if y else ""}</li>' for n, y in items)
        out.append(f'<div class="stack-group"><h3>{t(*title)}</h3><ul>{lis}</ul></div>')
    return "".join(out)


PAGE = f'''<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awaki Tchalim, senior full-stack engineer (Laravel, Vue.js)</title>
<meta name="description" content="Senior full-stack engineer based in Lomé. Since 2014 I have built and run SaaS platforms with Laravel and Vue.js for teams in Canada, France and Mauritius: payments, banking files, e-health.">
<meta property="og:type" content="website">
<meta property="og:title" content="Awaki Tchalim, senior full-stack engineer">
<meta property="og:description" content="SaaS platforms with Laravel and Vue.js, built and run for teams in Canada, France and Mauritius since 2014.">
<meta property="og:url" content="https://awaki.tchalim.dev/">
<meta property="og:image" content="https://awaki.tchalim.dev/assets/awaki-tchalim.jpg">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="fr_FR">
<meta name="twitter:card" content="summary">
<link rel="canonical" href="https://awaki.tchalim.dev/">
<link rel="icon" href="favicon.svg?v=20261208" type="image/svg+xml">
<script>
  (function () {{
    var l = null;
    try {{ l = localStorage.getItem('at-lang'); }} catch (e) {{}}
    if (l !== 'fr' && l !== 'en') l = (navigator.language || 'en').toLowerCase().indexOf('fr') === 0 ? 'fr' : 'en';
    document.documentElement.setAttribute('data-lang', l);
    document.documentElement.lang = l;
  }})();
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=20261208b">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Awaki Tchalim",
  "url": "https://awaki.tchalim.dev/",
  "image": "https://awaki.tchalim.dev/assets/awaki-tchalim.jpg",
  "jobTitle": "Senior Full-Stack Software Engineer",
  "email": "awaki@tchalim.dev",
  "address": {{ "@type": "PostalAddress", "addressLocality": "Lomé", "addressCountry": "TG" }},
  "sameAs": ["https://www.linkedin.com/in/awaki-tchalim/"],
  "knowsAbout": ["Laravel", "PHP", "Vue.js", "Flutter", "WordPress", "Docker", "REST API", "SaaS", "MySQL"],
  "knowsLanguage": ["fr", "en"],
  "worksFor": {{ "@type": "Organization", "name": "Latactik Agency" }},
  "alumniOf": {{ "@type": "EducationalOrganization", "name": "DEFITECH University" }}
}}
</script>
</head>
<body>
<a class="skip" href="#main">{t("Skip to content", "Aller au contenu")}</a>

<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="#top">Awaki Tchalim</a>
    <nav class="nav" aria-label="Sections">
      <a href="#work">{t("Work", "Réalisations")}</a>
      <a href="#experience">{t("Experience", "Parcours")}</a>
      <a href="#stack">{t("Stack", "Compétences")}</a>
      <a href="#contact">Contact</a>
    </nav>
    <div class="lang" role="group" aria-label="Language / Langue">
      <button type="button" data-set-lang="fr" aria-pressed="false">FR</button>
      <button type="button" data-set-lang="en" aria-pressed="true">EN</button>
    </div>
  </div>
</header>

<main id="main">
<section class="hero wrap" id="top">
  <div class="hero-text">
    <p class="kicker">Lomé, Togo · UTC+0 · {t("French, English", "Français, anglais")}</p>
    <h1>{t("Senior full-stack engineer for SaaS platforms that move money and hold sensitive records.",
           "Développeur full-stack senior, pour les plateformes SaaS qui font circuler de l'argent et gèrent des données sensibles.")}</h1>
    {t("I'm Awaki Tchalim. Since 2014 I have designed, built and run web platforms with Laravel and Vue.js, mostly remotely for teams in Canada, France and Mauritius. I take a product from the data model to the production server, and I stay to maintain it.",
       "Je m'appelle Awaki Tchalim. Depuis 2014, je conçois, développe et exploite des plateformes web en Laravel et Vue.js, le plus souvent à distance pour des équipes au Canada, en France et à Maurice. Je prends un produit du modèle de données jusqu'au serveur de production, et je reste pour le maintenir.", "p").replace('<p class="en">', '<p class="en lead">').replace('<p class="fr"', '<p class="fr lead"')}
    <div class="actions">
      <a class="btn btn-solid" href="#contact">{t("Write to me", "M'écrire")}</a>
      <a class="btn en" href="assets/cv/cv-awaki-tchalim-en-2026.pdf?v=20261208" download>Download my CV (PDF)</a>
      <a class="btn fr" lang="fr" href="assets/cv/cv-awaki-tchalim-fr-2026.pdf?v=20261208" download>Télécharger mon CV (PDF)</a>
    </div>
    <p class="avail"><span class="dot" aria-hidden="true"></span>{t("Open to freelance missions and remote roles.", "Disponible pour des missions freelance et des postes à distance.")}</p>
  </div>
  <figure class="portrait">
    <img src="assets/awaki-tchalim.jpg" alt="Awaki Tchalim" width="900" height="900">
  </figure>
</section>

<section class="facts wrap" aria-label="Key figures">
  <dl>
    <div><dt>2014</dt><dd>{t("first software shipped to production", "premier logiciel mis en production")}</dd></div>
    <div><dt>50+</dt><dd>{t("platforms, SaaS systems and websites delivered", "plateformes, systèmes SaaS et sites web livrés")}</dd></div>
    <div><dt>7</dt><dd>{t("developers on the largest team I have led", "développeurs dans la plus grande équipe que j'ai dirigée")}</dd></div>
    <div><dt>4</dt><dd>{t("client countries: Canada, France, Mauritius, Togo", "pays clients : Canada, France, Maurice, Togo")}</dd></div>
  </dl>
</section>

<section class="block wrap" id="what">
  <h2 class="label">{t("What I do", "Ce que je fais")}</h2>
  <div class="what-grid">{what_html()}</div>
</section>

<section class="block wrap" id="work">
  <h2 class="label">{t("Selected work", "Réalisations")}</h2>
  <div class="work-list">
{work_html()}
  </div>
</section>

<section class="block wrap" id="experience">
  <h2 class="label">{t("Experience", "Parcours")}</h2>
  <ol class="jobs">
{jobs_html()}
  </ol>
</section>

<section class="block wrap" id="stack">
  <h2 class="label">{t("Stack", "Compétences")}</h2>
  <div>
    <div class="stack-grid">{stack_html()}</div>
    <div class="edu">
      <div>
        <h3>{t("Education", "Formation")}</h3>
        <ul>
          <li><strong>{t("Bachelor's degree, Software Engineering", "Licence professionnelle en génie logiciel")}</strong><span>DEFITECH, Lomé · 2013 – 2014</span></li>
          <li><strong>{t("Higher National Diploma, Application Development", "BTS développeur d'applications")}</strong><span>DEFITECH, Lomé</span></li>
        </ul>
      </div>
      <div>
        <h3>{t("Languages", "Langues")}</h3>
        <ul>
          <li><strong>{t("French", "Français")}</strong><span>{t("native", "langue maternelle")}</span></li>
          <li><strong>{t("English", "Anglais")}</strong><span>{t("professional", "professionnel")}</span></li>
        </ul>
      </div>
      <div>
        <h3>CV</h3>
        <ul class="cv-links">
          <li><a href="assets/cv/cv-awaki-tchalim-fr-2026.pdf?v=20261208" download>Version française (PDF)</a></li>
          <li><a href="assets/cv/cv-awaki-tchalim-en-2026.pdf?v=20261208" download>English version (PDF)</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>
</main>

<section class="contact" id="contact">
  <div class="wrap contact-inner">
    <div class="contact-text">
      <h2>{t("A project, a mission or a role to fill?", "Un projet, une mission ou un poste à pourvoir ?")}</h2>
      {tb("Tell me what you need in a few lines. I will come back with precise questions or a proposal.",
          "Décrivez votre besoin en quelques lignes. Je reviens vers vous avec des questions précises ou une proposition.")}
      <ul class="contact-list">
        <li><span>Email</span><a href="mailto:awaki@tchalim.dev">awaki@tchalim.dev</a></li>
        <li><span>{t("Phone", "Téléphone")}</span><a href="tel:+22891412505">+228 91 41 25 05</a></li>
        <li><span>LinkedIn</span><a href="https://www.linkedin.com/in/awaki-tchalim/" target="_blank" rel="noopener">linkedin.com/in/awaki-tchalim</a></li>
      </ul>
    </div>
    <form class="form" id="contact-form" novalidate>
      <div class="field"><label for="f-name">{t("Your name", "Votre nom")}</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="f-email">{t("Your email", "Votre e-mail")}</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-subject">{t("Subject", "Objet")}</label><input id="f-subject" name="subject" type="text"></div>
      <div class="field"><label for="f-message">Message</label><textarea id="f-message" name="message" rows="5" required></textarea></div>
      <button class="btn btn-light" type="submit" id="f-submit">{t("Send the message", "Envoyer le message")}</button>
      <p class="form-msg" id="form-msg" role="status" aria-live="polite"></p>
      <p class="form-note">{t('Protected by reCAPTCHA. Google <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Privacy Policy</a> and <a href="https://policies.google.com/terms" target="_blank" rel="noopener">Terms</a> apply.',
                              'Protégé par reCAPTCHA. Les <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">règles de confidentialité</a> et <a href="https://policies.google.com/terms" target="_blank" rel="noopener">conditions</a> de Google s\'appliquent.')}</p>
    </form>
  </div>
  <footer class="wrap foot">
    <span>© 2026 Awaki Tchalim</span>
    <span>Lomé, Togo</span>
    <a href="#top">{t("Back to top", "Haut de page")} <span aria-hidden="true">↑</span></a>
  </footer>
</section>

<script src="app.js?v=20261208b" defer></script>
</body>
</html>
'''

open(f"{OUT}/index.html", "w", encoding="utf8").write(PAGE)
print("index.html", len(PAGE), "octets")
