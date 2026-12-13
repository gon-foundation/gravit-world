"""Content of gon.foundation (before: gravitopennetwork.org, gravit.world) in DE / FR / IT / EN.

Facts (names, dates, address) come from Dr. Alex Konviser (2026-10-07) and the
statutes in the Foundation's legal package. German is the legally authoritative
language; the Impressum exists only in DE / FR / IT.

PENDING(...) marks text that must be confirmed before going live; a production
build refuses to run while any remains.
"""


def PENDING(text: str) -> str:
    return f'<span class="pending" data-pending="1">{text}</span>'


SITE_URL = "https://gon.foundation"
EMAIL = "web@gravit.world"
EMAIL_SHOWN = "web [at] gravit.world"  # legal notice and privacy: shown, not linked (spam)
CONTACT = '<a href="/contact/">{}</a>'
CONTACT_LABEL = {"de": "Kontaktformular", "fr": "formulaire de contact", "it": "modulo di contatto", "en": "contact form"}
LANGS = ["de", "fr", "it", "en"]
LANG_NAMES = {"de": "Deutsch", "fr": "Français", "it": "Italiano", "en": "English"}
FOUNDED_ISO = "2023-02-12"

# ── board (order as given) ────────────────────────────────────────────────
BOARD = [
    ("konviser", "Dr. Alex Konviser", {
        "de": "Präsident und Vorsitzender des Vorstands", "fr": "Président du comité",
        "it": "Presidente del comitato direttivo", "en": "President and Chair of the Board"}),
    ("neumann", "Alexander Neumann", {
        "de": "Vizepräsident, Mitglied des Vorstands", "fr": "Vice-président, membre du comité",
        "it": "Vicepresidente, membro del comitato direttivo", "en": "Vice President, Board Member"}),
    ("luca", "Alexander Luca", {
        "de": "Vizepräsident, Mitglied des Vorstands", "fr": "Vice-président, membre du comité",
        "it": "Vicepresidente, membro del comitato direttivo", "en": "Vice President, Board Member"}),
    ("schwarzstein", "Walter Schwarzstein", {
        "de": "Vizepräsident, Mitglied des Vorstands", "fr": "Vice-président, membre du comité",
        "it": "Vicepresidente, membro del comitato direttivo", "en": "Vice President, Board Member"}),
    ("heinrich", "Johannes Heinrich", {
        "de": "Vizepräsident, Mitglied des Vorstands", "fr": "Vice-président, membre du comité",
        "it": "Vicepresidente, membro del comitato direttivo", "en": "Vice President, Board Member"}),
]

# ── navigation ────────────────────────────────────────────────────────────
NAV = ["foundation", "people", "governance", "projects", "publications", "news", "contact"]
FOOTER_NAV = ["statutes", "membership", "transparency", "impressum", "privacy"]
LABELS = {
    "foundation": {"de": "Foundation", "fr": "Fondation", "it": "Fondazione", "en": "Foundation"},
    "people": {"de": "Personen", "fr": "Personnes", "it": "Persone", "en": "People"},
    "governance": {"de": "Governance", "fr": "Gouvernance", "it": "Governance", "en": "Governance"},
    "projects": {"de": "Projekte", "fr": "Projets", "it": "Progetti", "en": "Projects"},
    "publications": {"de": "Publikationen", "fr": "Publications", "it": "Pubblicazioni", "en": "Publications"},
    "news": {"de": "Aktuelles", "fr": "Actualités", "it": "Attualità", "en": "News"},
    "contact": {"de": "Kontakt", "fr": "Contact", "it": "Contatto", "en": "Contact"},
    "statutes": {"de": "Statuten", "fr": "Statuts", "it": "Statuto", "en": "Statutes"},
    "membership": {"de": "Mitgliedschaft", "fr": "Adhésion", "it": "Adesione", "en": "Membership"},
    "transparency": {"de": "Transparenz", "fr": "Transparence", "it": "Trasparenza", "en": "Transparency"},
    "impressum": {"de": "Impressum", "fr": "Mentions légales", "it": "Note legali", "en": "Legal notice"},
    "privacy": {"de": "Datenschutz", "fr": "Protection des données", "it": "Protezione dei dati", "en": "Privacy"},
}
COMMON = {
    "legal_form": {"de": "Verein nach Schweizer Recht · Zürich", "fr": "Association de droit suisse · Zurich",
                   "it": "Associazione di diritto svizzero · Zurigo", "en": "Association under Swiss law · Zürich"},
    # same line as on gravit.space, with the Foundation's founding year
    "copyright": {l: "©2023 – 2026 Gravit Open Network Foundation · Gravit Open Network · Gravit Continuum · Gravit Quantum"
                  for l in ["de", "fr", "it", "en"]},
    "from": {"de": "Von", "fr": "De", "it": "Dalla", "en": "From"},
    "to_world": {"de": "in die Welt", "fr": "au reste du monde", "it": "al resto del mondo", "en": "to the rest of the world"},
    "address": {"de": "Dufourstrasse 56<br>8008 Zürich<br>Schweiz", "fr": "Dufourstrasse 56<br>8008 Zurich<br>Suisse",
                "it": "Dufourstrasse 56<br>8008 Zurigo<br>Svizzera", "en": "Dufourstrasse 56<br>8008 Zürich<br>Switzerland"},
    "board": {"de": "Vorstand", "fr": "Comité", "it": "Comitato direttivo", "en": "Board"},
    "german_prevails": {
        "de": "",
        "fr": "Les statuts sont publiés en allemand, seule version juridiquement déterminante.",
        "it": "Lo statuto è pubblicato in tedesco, unica versione giuridicamente determinante.",
        "en": "The statutes are published in German, the legally authoritative version."},
}

# ── home ──────────────────────────────────────────────────────────────────
HOME = {
    "title": "Gravit Open Network Foundation",
    "intro": {
        "de": "Die Gravit Open Network Foundation ist ein unabhängiger, gemeinnütziger Verein mit Sitz in Zürich. "
              "Sie erforscht, entwickelt und fördert offene wissenschaftliche und technische Grundlagen für verifizierbare "
              "Kommunikation, digitales Vertrauen und vertrauenswürdige autonome Systeme.",
        "fr": "La Gravit Open Network Foundation est une association indépendante à but non lucratif dont le siège est à Zurich. "
              "Elle étudie, développe et promeut des bases scientifiques et techniques ouvertes pour une communication vérifiable, "
              "la confiance numérique et des systèmes autonomes dignes de confiance.",
        "it": "La Gravit Open Network Foundation è un'associazione indipendente senza scopo di lucro con sede a Zurigo. "
              "Studia, sviluppa e promuove basi scientifiche e tecniche aperte per una comunicazione verificabile, "
              "la fiducia digitale e sistemi autonomi affidabili.",
        "en": "The Gravit Open Network Foundation is an independent non-profit association based in Zürich. "
              "It researches, develops and promotes open scientific and technical foundations for verifiable "
              "communication, digital trust and trustworthy autonomous systems."},
    "tiles": [
        ("foundation", {"de": "Zweck, Rechtsform und Grundsätze des Vereins.", "fr": "But, forme juridique et principes de l'association.",
                        "it": "Scopo, forma giuridica e principi dell'associazione.", "en": "Purpose, legal form and principles of the association."}),
        ("projects", {"de": "Offene Forschung: Gravit Triad, EES und Verifikation.", "fr": "Recherche ouverte : Gravit Triad, EES et vérification.",
                      "it": "Ricerca aperta: Gravit Triad, EES e verifica.", "en": "Open research: the Gravit Triad, EES and verification."}),
        ("people", {"de": "Der Vorstand der Foundation.", "fr": "Le comité de la fondation.",
                    "it": "Il comitato direttivo della fondazione.", "en": "The Foundation's Board."}),
        ("publications", {"de": "Offene Spezifikationen und Internet-Drafts.", "fr": "Spécifications ouvertes et Internet-Drafts.",
                          "it": "Specifiche aperte e Internet-Draft.", "en": "Open specifications and Internet-Drafts."}),
    ],
}

# ── pages: slug -> {"title": {lang}, "tagline": {lang}, "body": {lang}} ────
PAGES = {}

PAGES["foundation"] = {
    "title": LABELS["foundation"],
    "tagline": COMMON["legal_form"],
    "body": {
        "de": """
<h2>Über die Foundation</h2>
<p>Die Gravit Open Network Foundation ist ein Verein im Sinne von Art. 60 ff. des Schweizerischen Zivilgesetzbuches.
Sie verfolgt ausschliesslich gemeinnützige, wissenschaftliche, technologische und bildungsbezogene Zwecke und ist
unabhängig von politischen Parteien, Behörden, religiösen Organisationen und privaten wirtschaftlichen Einzelinteressen.</p>
<dl class="facts">
  <dt>Rechtsform</dt><dd>Verein nach Schweizer Recht</dd>
  <dt>Sitz</dt><dd>Zürich, Schweiz</dd>
  <dt>Gegründet</dt><dd>12. Februar 2023</dd>
  <dt>Adresse</dt><dd>Dufourstrasse 56, 8008 Zürich</dd>
</dl>
<h2>Zweck</h2>
<p>Zweck des Vereins ist die Erforschung, Entwicklung, Dokumentation und Förderung offener wissenschaftlicher und
technologischer Grundlagen für verifizierbare Kommunikation, digitale Vertrauenssysteme, verteilte Systeme, künstliche
Intelligenz, autonome Systeme, sichere digitale Infrastruktur und unabhängige Verifikation. Die Foundation fördert
insbesondere unabhängige und reproduzierbare Forschung, offene Protokolle und Standards, freie Software,
wissenschaftliche Bildungsarbeit und internationale Zusammenarbeit.</p>
<h2>Grundsätze</h2>
<ul>
  <li><strong>Gemeinnützig:</strong> keine Erwerbs- oder Selbsthilfezwecke; alle Mittel sind unwiderruflich dem Zweck gewidmet.</li>
  <li><strong>Unabhängig:</strong> Zusammenarbeit nur, wenn sie dem Zweck dient und die Unabhängigkeit wahrt.</li>
  <li><strong>Offen:</strong> Forschungsergebnisse, Spezifikationen und Software werden möglichst öffentlich zugänglich gemacht.</li>
  <li><strong>Transparent:</strong> nachvollziehbare Dokumentation von Tätigkeit, Governance und Entscheidungen.</li>
</ul>""",
        "fr": """
<h2>À propos de la fondation</h2>
<p>La Gravit Open Network Foundation est une association au sens des art. 60 ss du Code civil suisse. Elle poursuit
exclusivement des buts d'utilité publique, scientifiques, technologiques et éducatifs, et est indépendante des partis
politiques, des autorités, des organisations religieuses et des intérêts économiques privés particuliers.</p>
<dl class="facts">
  <dt>Forme juridique</dt><dd>Association de droit suisse</dd>
  <dt>Siège</dt><dd>Zurich, Suisse</dd>
  <dt>Fondée le</dt><dd>12 février 2023</dd>
  <dt>Adresse</dt><dd>Dufourstrasse 56, 8008 Zurich</dd>
</dl>
<h2>But</h2>
<p>L'association a pour but la recherche, le développement, la documentation et la promotion de bases scientifiques et
technologiques ouvertes pour la communication vérifiable, les systèmes de confiance numérique, les systèmes distribués,
l'intelligence artificielle, les systèmes autonomes, les infrastructures numériques sûres et la vérification indépendante.
Elle encourage notamment la recherche indépendante et reproductible, les protocoles et standards ouverts, les logiciels
libres, la formation scientifique et la coopération internationale.</p>
<h2>Principes</h2>
<ul>
  <li><strong>Utilité publique :</strong> aucun but lucratif ni d'entraide ; tous les moyens sont affectés irrévocablement au but.</li>
  <li><strong>Indépendance :</strong> coopérations uniquement si elles servent le but et préservent l'indépendance.</li>
  <li><strong>Ouverture :</strong> résultats de recherche, spécifications et logiciels rendus publics dans la mesure du possible.</li>
  <li><strong>Transparence :</strong> documentation traçable des activités, de la gouvernance et des décisions.</li>
</ul>""",
        "it": """
<h2>La fondazione</h2>
<p>La Gravit Open Network Foundation è un'associazione ai sensi degli art. 60 segg. del Codice civile svizzero. Persegue
esclusivamente scopi di pubblica utilità, scientifici, tecnologici e formativi ed è indipendente da partiti politici,
autorità, organizzazioni religiose e singoli interessi economici privati.</p>
<dl class="facts">
  <dt>Forma giuridica</dt><dd>Associazione di diritto svizzero</dd>
  <dt>Sede</dt><dd>Zurigo, Svizzera</dd>
  <dt>Fondata il</dt><dd>12 febbraio 2023</dd>
  <dt>Indirizzo</dt><dd>Dufourstrasse 56, 8008 Zurigo</dd>
</dl>
<h2>Scopo</h2>
<p>Scopo dell'associazione è la ricerca, lo sviluppo, la documentazione e la promozione di basi scientifiche e
tecnologiche aperte per la comunicazione verificabile, i sistemi di fiducia digitale, i sistemi distribuiti,
l'intelligenza artificiale, i sistemi autonomi, le infrastrutture digitali sicure e la verifica indipendente. Promuove in
particolare la ricerca indipendente e riproducibile, protocolli e standard aperti, il software libero, la formazione
scientifica e la cooperazione internazionale.</p>
<h2>Principi</h2>
<ul>
  <li><strong>Pubblica utilità:</strong> nessuno scopo di lucro o di mutuo aiuto; tutti i mezzi sono destinati irrevocabilmente allo scopo.</li>
  <li><strong>Indipendenza:</strong> collaborazioni solo se servono lo scopo e ne preservano l'indipendenza.</li>
  <li><strong>Apertura:</strong> risultati di ricerca, specifiche e software resi pubblici per quanto possibile.</li>
  <li><strong>Trasparenza:</strong> documentazione tracciabile di attività, governance e decisioni.</li>
</ul>""",
        "en": """
<h2>About the Foundation</h2>
<p>The Gravit Open Network Foundation is an association under Articles 60 et seq. of the Swiss Civil Code. It pursues
exclusively non-profit, scientific, technological and educational purposes and is independent of political parties,
public authorities, religious organisations and individual private economic interests.</p>
<dl class="facts">
  <dt>Legal form</dt><dd>Association under Swiss law (Verein)</dd>
  <dt>Seat</dt><dd>Zürich, Switzerland</dd>
  <dt>Founded</dt><dd>12 February 2023</dd>
  <dt>Address</dt><dd>Dufourstrasse 56, 8008 Zürich</dd>
</dl>
<h2>Purpose</h2>
<p>The association researches, develops, documents and promotes open scientific and technological foundations for
verifiable communication, digital trust systems, distributed systems, artificial intelligence, autonomous systems,
secure digital infrastructure and independent verification. In particular it supports independent and reproducible
research, open protocols and standards, free software, scientific education and international cooperation.</p>
<h2>Principles</h2>
<ul>
  <li><strong>Non-profit:</strong> no commercial or mutual-benefit purposes; all funds are irrevocably dedicated to the purpose.</li>
  <li><strong>Independent:</strong> cooperation only where it serves the purpose and preserves independence.</li>
  <li><strong>Open:</strong> research results, specifications and software are made public wherever possible.</li>
  <li><strong>Transparent:</strong> traceable documentation of activities, governance and decisions.</li>
</ul>"""},
}

PAGES["people"] = {
    "title": LABELS["people"],
    "tagline": {"de": "Vorstand", "fr": "Comité", "it": "Comitato direttivo", "en": "Board"},
    "body": {l: "{board}" for l in LANGS},
}

PAGES["governance"] = {
    "title": LABELS["governance"],
    "tagline": {"de": "Wie die Foundation geführt wird", "fr": "Comment la fondation est dirigée",
                "it": "Come è guidata la fondazione", "en": "How the Foundation is run"},
    "body": {
        "de": """
<h2>Vereinsversammlung</h2>
<p>Oberstes Organ. Sie tagt mindestens einmal jährlich und entscheidet unter anderem über Statuten, Wahl des Vorstands,
Jahresbericht, Jahresrechnung, Budget und Auflösung. Statutenänderungen erfordern eine Zweidrittelmehrheit.</p>
<h2>Vorstand</h2>
<p>Leitungs- und Verwaltungsorgan aus mindestens zwei Personen, gewählt für zwei Jahre. Er führt die laufenden Geschäfte,
verwaltet das Vereinsvermögen und vertritt den Verein. Präsident ist Dr. Alex Konviser.</p>
<h2>Zeichnungsberechtigung</h2>
<p>Rechtlich verbindliche Verpflichtungen erfordern die Kollektivunterschrift zu zweien.</p>
<h2>Interessenkonflikte</h2>
<p>Interessenkonflikte sind offenzulegen; betroffene Personen nehmen an Beratung und Beschluss nicht teil. Geschäfte mit
Vorstandsmitgliedern erfolgen zu marktüblichen und transparenten Bedingungen.</p>
<h2>Vergütung und Spesen</h2>
<p>Der Vorstand ist grundsätzlich ehrenamtlich tätig. Ersetzt werden effektive, belegte Auslagen. Eine angemessene
Vergütung für besondere Leistungen ist nur nach Vergütungsreglement und ohne Mitwirkung der betroffenen Person möglich.</p>
<h2>Rechnungswesen</h2>
<p>Das Geschäftsjahr entspricht dem Kalenderjahr. Die Jahresrechnung wird der Vereinsversammlung zur Genehmigung vorgelegt.</p>""",
        "fr": """
<h2>Assemblée générale</h2>
<p>Organe suprême. Elle se réunit au moins une fois par an et décide notamment des statuts, de l'élection du comité, du
rapport annuel, des comptes, du budget et de la dissolution. Les modifications statutaires requièrent une majorité des deux tiers.</p>
<h2>Comité</h2>
<p>Organe de direction et d'administration d'au moins deux personnes, élues pour deux ans. Il gère les affaires
courantes, administre le patrimoine et représente l'association. Le président est Dr. Alex Konviser.</p>
<h2>Pouvoir de signature</h2>
<p>Les engagements juridiquement contraignants requièrent la signature collective à deux.</p>
<h2>Conflits d'intérêts</h2>
<p>Les conflits d'intérêts doivent être déclarés ; les personnes concernées ne participent ni aux délibérations ni aux
décisions. Les transactions avec des membres du comité se font à des conditions usuelles et transparentes.</p>
<h2>Rémunération et frais</h2>
<p>Le comité agit en principe bénévolement. Les frais effectifs et justifiés sont remboursés. Une rémunération appropriée
pour des prestations particulières n'est possible que selon le règlement de rémunération et sans la participation de la personne concernée.</p>
<h2>Comptabilité</h2>
<p>L'exercice correspond à l'année civile. Les comptes annuels sont soumis à l'approbation de l'assemblée générale.</p>""",
        "it": """
<h2>Assemblea dei soci</h2>
<p>Organo supremo. Si riunisce almeno una volta all'anno e decide tra l'altro su statuto, elezione del comitato, rapporto
annuale, conti, budget e scioglimento. Le modifiche statutarie richiedono una maggioranza dei due terzi.</p>
<h2>Comitato direttivo</h2>
<p>Organo di direzione e amministrazione di almeno due persone, elette per due anni. Gestisce gli affari correnti,
amministra il patrimonio e rappresenta l'associazione. Il presidente è il Dr. Alex Konviser.</p>
<h2>Diritto di firma</h2>
<p>Gli impegni giuridicamente vincolanti richiedono la firma collettiva a due.</p>
<h2>Conflitti di interesse</h2>
<p>I conflitti di interesse devono essere dichiarati; le persone interessate non partecipano a deliberazioni e decisioni.
Le transazioni con membri del comitato avvengono a condizioni usuali e trasparenti.</p>
<h2>Retribuzione e spese</h2>
<p>Il comitato opera di principio a titolo onorifico. Sono rimborsate le spese effettive e documentate. Una retribuzione
adeguata per prestazioni particolari è possibile solo secondo il regolamento delle retribuzioni e senza la partecipazione della persona interessata.</p>
<h2>Contabilità</h2>
<p>L'esercizio corrisponde all'anno civile. I conti annuali sono sottoposti all'approvazione dell'assemblea dei soci.</p>""",
        "en": """
<h2>General Assembly</h2>
<p>The supreme body. It meets at least once a year and decides, among other things, on the statutes, the election of
the Board, the annual report and accounts, the budget and dissolution. Amending the statutes requires a two-thirds majority.</p>
<h2>Board</h2>
<p>The management body of at least two members, elected for two years. It runs day-to-day business, manages the
association's assets and represents it. The President is Dr. Alex Konviser.</p>
<h2>Signing authority</h2>
<p>Legally binding commitments require the joint signature of two authorised persons.</p>
<h2>Conflicts of interest</h2>
<p>Conflicts of interest must be disclosed; those concerned take no part in deliberation or decision. Transactions with
Board members are made on arm's-length, transparent terms.</p>
<h2>Remuneration and expenses</h2>
<p>Board members serve on an honorary basis. Actual, documented expenses are reimbursed. Reasonable remuneration for
special services is possible only under the remuneration regulation and without the participation of the person concerned.</p>
<h2>Accounts</h2>
<p>The financial year is the calendar year. The annual accounts are submitted to the General Assembly for approval.</p>"""},
}

PAGES["statutes"] = {
    "title": LABELS["statutes"],
    # new version; replaces the original statutes adopted at the founding assembly of 12 Feb 2023
    "tagline": {"de": "Fassung vom 7. Oktober 2026", "fr": "Version du 7 octobre 2026",
                "it": "Versione del 7 ottobre 2026", "en": "Version of 7 October 2026"},
    # body is generated from STATUTEN_DE (German only, authoritative)
    "body": {l: "{statutes}" for l in LANGS},
}

OVERVIEW_EN = """
<p>Gravit Open Network is a distributed system designed to establish verifiable trust and semantic clarity in
environments where artificial intelligence operates autonomously and at scale.</p>
<p>The core of the system is Epistemic Execution Systems (EES), a formal standard in which every unit of knowledge is
inseparable from its origin, its reasoning trajectory, and the conditions of its formation. Knowledge is preserved as a
complete epistemic structure that can be independently replayed, audited, and validated. Verification is treated as a
system-level primitive rather than an external step.</p>
<p>The architecture is implemented as the Gravit Triad. The <strong>Gravit Open Network</strong> layer provides secure
communication between AI agents. The <strong>Gravit Continuum</strong> serves as a semantic verification environment
where independent validators evaluate logic and factual consistency; outputs are not accepted by default and must
withstand adversarial conditions and conflicting interpretations. Only knowledge that remains stable under pressure
becomes a verifiable state. The <strong>Gravit Quantum</strong> layer enables high-dimensional reasoning through
integrated computational models.</p>
<p>Truth is not declared but continuously validated. Gravit is designed with a people-first constraint: every decision
and knowledge state can be traced and verified. The Gravit Open Network is currently in testnet, with mainnet planned
for Q4 2026. <em>(Update 27 November 2026: the mainnet date is now 12 December 2026.)</em> <em>(Update 13 December 2026: the root key procedure started on 12 December; the ceremony and mainnet are now on 15 December 2026.)</em></p>"""

OVERVIEW = {
    "en": OVERVIEW_EN,
    "de": """
<p>Gravit Open Network ist ein verteiltes System, das verifizierbares Vertrauen und semantische Klarheit dort schaffen
soll, wo künstliche Intelligenz autonom und in grossem Massstab arbeitet.</p>
<p>Kern des Systems sind Epistemic Execution Systems (EES), ein formaler Standard, bei dem jede Wissenseinheit untrennbar
mit ihrer Herkunft, ihrem Begründungsweg und den Bedingungen ihrer Entstehung verbunden bleibt. Wissen wird als
vollständige epistemische Struktur bewahrt, die unabhängig nachvollzogen, geprüft und validiert werden kann. Verifikation
ist ein Grundbaustein des Systems und kein nachgelagerter Schritt.</p>
<p>Umgesetzt wird dies in der Gravit Triad. Die Ebene <strong>Gravit Open Network</strong> ermöglicht sichere
Kommunikation zwischen KI-Agenten. <strong>Gravit Continuum</strong> ist eine Umgebung für semantische Verifikation, in der
unabhängige Validatoren Logik und sachliche Konsistenz prüfen; Ergebnisse gelten nicht automatisch als akzeptiert und
müssen widersprüchlichen Bedingungen standhalten. Nur Wissen, das unter Druck stabil bleibt, wird zu einem verifizierbaren
Zustand. <strong>Gravit Quantum</strong> ermöglicht hochdimensionales Schliessen durch integrierte Rechenmodelle.</p>
<p>Wahrheit wird nicht erklärt, sondern fortlaufend überprüft. Gravit folgt dem Grundsatz «der Mensch zuerst»: Jede
Entscheidung und jeder Wissenszustand ist nachvollziehbar und überprüfbar. Das Gravit Open Network befindet sich im
Testnetz; das Hauptnetz ist für das vierte Quartal 2026 geplant. <em>(Stand 27. November 2026: Das Hauptnetz ist jetzt für den 12. Dezember 2026 geplant.)</em> <em>(Stand 13. Dezember 2026: Das Verfahren für die Root-Schlüssel hat am 12. Dezember begonnen; Zeremonie und Hauptnetz jetzt am 15. Dezember 2026.)</em></p>""",
    "fr": """
<p>Gravit Open Network est un système distribué conçu pour établir une confiance vérifiable et une clarté sémantique là
où l'intelligence artificielle opère de manière autonome et à grande échelle.</p>
<p>Au cœur du système se trouvent les Epistemic Execution Systems (EES), un standard formel dans lequel chaque unité de
connaissance reste indissociable de son origine, de son raisonnement et des conditions de sa formation. La connaissance
est conservée comme une structure épistémique complète, qui peut être rejouée, auditée et validée de manière
indépendante. La vérification est une primitive du système et non une étape externe.</p>
<p>L'architecture est mise en œuvre dans la Gravit Triad. La couche <strong>Gravit Open Network</strong> assure une
communication sûre entre agents d'IA. <strong>Gravit Continuum</strong> est un environnement de vérification sémantique où
des validateurs indépendants évaluent la logique et la cohérence factuelle ; aucun résultat n'est accepté par défaut et
chacun doit résister à des conditions adverses. Seule une connaissance qui reste stable sous pression devient un état
vérifiable. <strong>Gravit Quantum</strong> permet un raisonnement de haute dimension par des modèles de calcul intégrés.</p>
<p>La vérité n'est pas déclarée, elle est validée en continu. Gravit place l'humain au premier plan : chaque décision et
chaque état de connaissance sont traçables et vérifiables. Le Gravit Open Network est actuellement en testnet ; le
mainnet est prévu pour le quatrième trimestre 2026. <em>(Mise à jour du 27 novembre 2026 : le mainnet est désormais prévu pour le 12 décembre 2026.)</em> <em>(Mise à jour du 13 décembre 2026 : la procédure des clés racines a commencé le 12 décembre ; cérémonie et mainnet désormais le 15 décembre 2026.)</em></p>""",
    "it": """
<p>Gravit Open Network è un sistema distribuito pensato per creare fiducia verificabile e chiarezza semantica dove
l'intelligenza artificiale opera in modo autonomo e su larga scala.</p>
<p>Il cuore del sistema sono gli Epistemic Execution Systems (EES), uno standard formale in cui ogni unità di conoscenza
resta inseparabile dalla sua origine, dal suo percorso di ragionamento e dalle condizioni in cui si è formata. La
conoscenza è conservata come struttura epistemica completa, che può essere ripercorsa, verificata e convalidata in modo
indipendente. La verifica è una primitiva del sistema e non un passaggio esterno.</p>
<p>L'architettura è realizzata nella Gravit Triad. Il livello <strong>Gravit Open Network</strong> garantisce una
comunicazione sicura tra agenti di IA. <strong>Gravit Continuum</strong> è un ambiente di verifica semantica in cui
validatori indipendenti valutano logica e coerenza fattuale; nessun risultato è accettato per impostazione predefinita e
ognuno deve resistere a condizioni avverse. Solo la conoscenza che rimane stabile sotto pressione diventa uno stato
verificabile. <strong>Gravit Quantum</strong> consente un ragionamento ad alta dimensionalità tramite modelli di calcolo integrati.</p>
<p>La verità non viene dichiarata, ma convalidata continuamente. Gravit mette al primo posto le persone: ogni decisione e
ogni stato di conoscenza sono tracciabili e verificabili. Il Gravit Open Network è attualmente in testnet; la mainnet è
prevista per il quarto trimestre 2026. <em>(Aggiornamento del 27 novembre 2026: la mainnet è ora prevista per il 12 dicembre 2026.)</em> <em>(Aggiornamento del 13 dicembre 2026: la procedura delle chiavi radice è iniziata il 12 dicembre; cerimonia e mainnet ora il 15 dicembre 2026.)</em></p>""",
}

PROJECT_LIST = {
    "de": """
<h2>Laufende Projekte</h2>
<ul>
  <li><strong>Epistemic Execution Systems (EES)</strong> – formaler Standard für nachvollziehbares, überprüfbares Wissen. Status: in Entwicklung.</li>
  <li><strong>Offene Standardisierung</strong> – Spezifikationen als IETF Internet-Drafts (siehe <a href="../publications/">Publikationen</a>).</li>
  <li><strong>Referenzimplementierung</strong> – quelloffener Verifier, der die Regeln reproduzierbar umsetzt und gemeinsam mit Testvektoren geprüft wird.</li>
</ul>
<p class="note">Technische Details und Code: <a href="https://gravitopennetwork.org">gravitopennetwork.org</a> · Gravit Verifier: <a href="https://gravitverifier.space">gravitverifier.space</a></p>""",
    "fr": """
<h2>Projets en cours</h2>
<ul>
  <li><strong>Epistemic Execution Systems (EES)</strong> – standard formel pour une connaissance traçable et vérifiable. Statut : en développement.</li>
  <li><strong>Standardisation ouverte</strong> – spécifications sous forme d'Internet-Drafts de l'IETF (voir <a href="../publications/">Publications</a>).</li>
  <li><strong>Implémentation de référence</strong> – vérificateur open source appliquant les règles de façon reproductible, contrôlé par des vecteurs de test.</li>
</ul>
<p class="note">Détails techniques et code : <a href="https://gravitopennetwork.org">gravitopennetwork.org</a> · Gravit Verifier: <a href="https://gravitverifier.space">gravitverifier.space</a></p>""",
    "it": """
<h2>Progetti in corso</h2>
<ul>
  <li><strong>Epistemic Execution Systems (EES)</strong> – standard formale per una conoscenza tracciabile e verificabile. Stato: in sviluppo.</li>
  <li><strong>Standardizzazione aperta</strong> – specifiche come Internet-Draft dell'IETF (vedi <a href="../publications/">Pubblicazioni</a>).</li>
  <li><strong>Implementazione di riferimento</strong> – verificatore open source che applica le regole in modo riproducibile, controllato con vettori di test.</li>
</ul>
<p class="note">Dettagli tecnici e codice: <a href="https://gravitopennetwork.org">gravitopennetwork.org</a> · Gravit Verifier: <a href="https://gravitverifier.space">gravitverifier.space</a></p>""",
    "en": """
<h2>Current projects</h2>
<ul>
  <li><strong>Epistemic Execution Systems (EES)</strong> – a formal standard for traceable, verifiable knowledge. Status: in development.</li>
  <li><strong>Open standardisation</strong> – specifications published as IETF Internet-Drafts (see <a href="../publications/">Publications</a>).</li>
  <li><strong>Reference implementation</strong> – an open-source verifier that applies the rules reproducibly, checked against shared test vectors.</li>
</ul>
<p class="note">Technical details and code: <a href="https://gravitopennetwork.org">gravitopennetwork.org</a> · Gravit Verifier: <a href="https://gravitverifier.space">gravitverifier.space</a></p>""",
}

PAGES["projects"] = {
    "title": LABELS["projects"],
    "tagline": {"de": "Gravit Triad", "fr": "Gravit Triad", "it": "Gravit Triad", "en": "The Gravit Triad"},
    "body": {l: OVERVIEW[l] + PROJECT_LIST[l] for l in LANGS},
}

# Each publication links to the exact published version (not the generic document page),
# plus parallel publications (e.g. the Foundation's LinkedIn post) when there is one.
IETF = "https://datatracker.ietf.org/doc"
ARCHIVE = "https://www.ietf.org/archive/id"
LINKEDIN = {  # the Foundation's LinkedIn posts (tracking parameters removed)
    "gevp-04": "https://www.linkedin.com/posts/gravit-open-network_github-gravitopennetworkgravitnet-canonical-activity-7487139690001760256-bX3I",
    "testnet": "https://www.linkedin.com/posts/gravit-open-network_gravit-verifiableintelligence-gravotcore-activity-7488256075712880641-ZfMD",
    "gevp-06": "https://www.linkedin.com/posts/gravit-open-network_gravitopennetwork-ietf-gevp-activity-7490842551374024704-miMX",
    "two-track": "https://www.linkedin.com/posts/gravit-open-network_euaiact-ietf-gevp-activity-7501247819274616832-p609",
}
DRAFTS = [
    # (date, title, name, current rev, all revs oldest first, {rev: {label: url}} parallel publications)
    ("2026-11-02", "GEVP – Gravit Epistemic Verification Protocol", "draft-gravit-gevp", "12",
     ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"],
     {"04": {"LinkedIn": LINKEDIN["gevp-04"]}, "06": {"LinkedIn": LINKEDIN["gevp-06"]},
      "07": {"LinkedIn": LINKEDIN["two-track"]}}),
    ("2026-11-01", "Graviteron: a unit for the weight of evidence (experimental)", "draft-gravit-graviteron", "00", ["00"], {}),
    ("2026-08-09", "VEDS – Verifiable Epistemic Decision Standard", "draft-gravit-verifiable-epistemic-decision", "00",
     ["00"], {"00": {"LinkedIn": LINKEDIN["two-track"]}}),
    ("2026-07-21", "VCP – Verifiable Convergence Protocol (superseded: renamed GEVP to avoid a name collision with draft-kamimura-scitt-vcp)", "draft-gravit-vcp", "01", ["00", "01"], {}),
]
CODE = [
    ("Gravit Grover", "https://github.com/gon-foundation/gravit-grover"),
    ("Gravit Verifier", "https://github.com/gon-foundation/verifier"),
]
EARLIER = {"de": "Frühere Fassungen", "fr": "Versions antérieures", "it": "Versioni precedenti", "en": "Earlier versions"}
CODE_TEXT = {"de": "Quellcode", "fr": "Code source", "it": "Codice sorgente", "en": "Source code"}


def draft_links(name, rev, extra):
    """Direct links to one published draft version: datatracker page, full text, parallel posts."""
    links = [(f"{name}-{rev}", f"{IETF}/{name}/{rev}/"), ("HTML", f"{ARCHIVE}/{name}-{rev}.html"),
             ("TXT", f"{ARCHIVE}/{name}-{rev}.txt")] + list(extra.items())
    return " · ".join(f'<a href="{u}">{t}</a>' for t, u in links)


RFC_GOAL = {
    "de": "<strong>Unser Ziel: die Veröffentlichung von GEVP als RFC.</strong>",
    "fr": "<strong>Notre objectif : la publication de GEVP en tant que RFC.</strong>",
    "it": "<strong>Il nostro obiettivo: la pubblicazione di GEVP come RFC.</strong>",
    "en": "<strong>Our goal: publication of GEVP as an RFC.</strong>",
}
PUB_TEXT = {
    "de": ("Internet-Drafts", "Internet-Drafts sind Einzeleinreichungen; sie sind nicht von der IETF verabschiedet und haben im Standardisierungsprozess keinen formellen Status."),
    "fr": ("Internet-Drafts", "Les Internet-Drafts sont des soumissions individuelles ; ils ne sont pas approuvés par l'IETF et n'ont pas de statut formel dans le processus de normalisation."),
    "it": ("Internet-Draft", "Gli Internet-Draft sono contributi individuali; non sono approvati dall'IETF e non hanno uno status formale nel processo di standardizzazione."),
    "en": ("Internet-Drafts", "Internet-Drafts are individual submissions; they are not endorsed by the IETF and have no formal standing in the IETF standards process."),
}
def revisions_html(lang, name, current, revs, posts):
    earlier = [r for r in revs if r != current]
    if not earlier:
        return ""
    return (f'<div class="links">{EARLIER[lang]}: ' + " · ".join(
        f'<a href="{IETF}/{name}/{r}/">-{r}</a>'
        + "".join(f' (<a href="{u}">{t}</a>)' for t, u in posts.get(r, {}).items())
        for r in reversed(earlier)) + "</div>")


PAGES["publications"] = {
    "title": LABELS["publications"],
    "tagline": {"de": "Offene Spezifikationen", "fr": "Spécifications ouvertes", "it": "Specifiche aperte", "en": "Open specifications"},
    "body": {l: f"<h2>{PUB_TEXT[l][0]}</h2>\n<ul class=\"entries\">\n" + "".join(
        f'<li><div class="date">{d}</div><div class="title">{t}</div>'
        f'<div class="links">{draft_links(n, r, p.get(r, {}))}</div>{revisions_html(l, n, r, rs, p)}</li>\n'
        for d, t, n, r, rs, p in DRAFTS) + f"</ul>\n<p>{RFC_GOAL[l]}</p>\n<p class=\"note\">{PUB_TEXT[l][1]}</p>"
        + f"\n<h2>{CODE_TEXT[l]}</h2>\n<ul>" + "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in CODE) + "</ul>"
        for l in LANGS},
}

VR = "https://github.com/gon-foundation/verifier"
def L(*pairs): return " · ".join(f'<a href="{u}">{t}</a>' for t, u in pairs)
NEW = [
 ("2026-11-25",
  {"de": "Gravit Verifier: ehrlichere Belege", "fr": "Gravit Verifier : des reçus plus honnêtes",
   "it": "Gravit Verifier: ricevute più oneste", "en": "Gravit Verifier: more honest receipts"},
  {"de": "Jede Quittung des Dienstes nennt jetzt signiert, aus welchem Register der Prüfer stammt: Testregister, eigenes Register oder keines (registry_status). Die Seite sagt offen, was ein Beleg zeigt und was nicht: Er macht jede spätere Änderung sichtbar, beweist aber nicht, dass eine Aussage wahr ist. Stand heute: Testschlüssel, noch keine Kunden im Produktivbetrieb.",
   "fr": "Chaque reçu du service indique désormais, sous signature, de quel registre provient le vérificateur : registre de test, registre propre ou aucun (registry_status). Le site dit clairement ce qu'un reçu montre et ce qu'il ne montre pas : il rend visible toute modification ultérieure, mais ne prouve pas qu'une affirmation est vraie. État actuel : clés de test, pas encore de clients en production.",
   "it": "Ogni ricevuta del servizio indica ora, firmato, da quale registro proviene il verificatore: registro di test, registro proprio o nessuno (registry_status). Il sito dice chiaramente cosa mostra una ricevuta e cosa no: rende visibile ogni modifica successiva, ma non prova che un'affermazione sia vera. Stato attuale: chiavi di test, ancora nessun cliente in produzione.",
   "en": "Every receipt from the service now states, signed, which registry the verifier comes from: test registry, own registry or none (registry_status). The site says plainly what a receipt shows and what it does not: it makes any later change visible, but it does not prove that a claim is true. Status today: test keys, no customers in production yet."},
  L(("gravitverifier.space", "https://gravitverifier.space/"))),
 ("2026-11-14",
  {"de": "Wiederholung auf einer zweiten Maschine: 10 Millionen Fälle, alle gleich", "fr": "Nouvelle exécution sur une seconde machine : 10 millions de cas, tous identiques",
   "it": "Ripetizione su una seconda macchina: 10 milioni di casi, tutti identici", "en": "Re-run on a second machine: 10 million cases, all identical"},
  {"de": "Jeder zehnte Seed des Laufs vom 9. bis 10. November wurde auf einem Cloud-Server in Genf wiederholt, bei einem anderen Anbieter, mit neuerem Python und Rust, aus einem frischen Klon. 1000 von 1000 Seed-Berichten stimmen mit den veröffentlichten überein. Die Ergebnisse hängen also nicht von der ursprünglichen Maschine ab. Eine Wiederholung durch dasselbe Team, keine unabhängige Prüfung durch Dritte.",
   "fr": "Une graine sur dix de l'exécution des 9 et 10 novembre a été rejouée sur un serveur cloud à Genève, chez un autre fournisseur, avec des versions plus récentes de Python et de Rust, à partir d'un clone neuf. 1000 rapports de graine sur 1000 sont identiques aux rapports publiés. Les résultats ne dépendent donc pas de la machine d'origine. Une nouvelle exécution par la même équipe, pas une revue indépendante.",
   "it": "Un seed su dieci dell'esecuzione del 9 e 10 novembre è stato ripetuto su un server cloud a Ginevra, presso un altro fornitore, con Python e Rust più recenti, da un clone nuovo. 1000 report di seed su 1000 coincidono con quelli pubblicati. I risultati quindi non dipendono dalla macchina originale. Una ripetizione dello stesso team, non una verifica indipendente di terzi.",
   "en": "Every tenth seed of the run of 9 to 10 November was repeated on a cloud server in Geneva, at another provider, with newer Python and Rust, from a fresh clone. 1000 of 1000 seed reports match the published ones. The results therefore do not depend on the original machine. A re-run by the same team, not an independent third-party review."},
  L(("rerun-2026-11-14", VR + "/tree/main/reports/rerun-2026-11-14"))),
 ("2026-11-10",
  {"de": "Zweiter Lauf: 100 Millionen Fälle mit gezielt manipulierten Eingaben", "fr": "Deuxième exécution : 100 millions de cas avec des entrées délibérément manipulées",
   "it": "Seconda esecuzione: 100 milioni di casi con input manipolati di proposito", "en": "Second run: 100 million cases with deliberately manipulated input"},
  {"de": "Die Referenzimplementierung in Python und die Portierung in Rust entschieden erneut 100.000.000 von 100.000.000 Fällen identisch, diesmal überwiegend mit Eingaben ausserhalb der Testvektoren: falsche JSON-Typen und Extremwerte, fehlende oder unbekannte Felder, grosse Mengen von Belegen und manipulierte Ed25519-Signaturen. Kein Absturz, kein Fall, in dem nur eine Seite die Eingabe ablehnte. Alle Daten sind veröffentlicht; jeder Teil lässt sich wiederholen.",
   "fr": "L'implémentation de référence en Python et le portage en Rust ont de nouveau décidé 100 000 000 de cas sur 100 000 000 de façon identique, cette fois surtout avec des entrées hors des vecteurs de test : mauvais types JSON et valeurs extrêmes, champs manquants ou inconnus, grands ensembles de preuves et signatures Ed25519 manipulées. Aucun plantage, aucun cas où un seul côté a rejeté l'entrée. Toutes les données sont publiées ; chaque partie peut être rejouée.",
   "it": "L'implementazione di riferimento in Python e il porting in Rust hanno di nuovo deciso in modo identico 100.000.000 di casi su 100.000.000, questa volta soprattutto con input fuori dai vettori di test: tipi JSON errati e valori estremi, campi mancanti o sconosciuti, grandi insiemi di prove e firme Ed25519 manipolate. Nessun crash, nessun caso in cui un solo lato ha rifiutato l'input. Tutti i dati sono pubblicati; ogni parte si può ripetere.",
   "en": "The Python reference implementation and the Rust port again decided 100,000,000 of 100,000,000 cases identically, this time mostly with input outside the test vectors: wrong JSON types and extreme values, missing or unknown fields, large sets of records and manipulated Ed25519 signatures. No crash, no case in which only one side rejected the input. All data is published; any part can be repeated."},
  L(("difftest-ext-2026-11-10", VR + "/tree/main/reports/difftest-ext-2026-11-10"))),
 ("2026-11-09",
  {"de": "gravit.world: Manifest und vier Lektionen", "fr": "gravit.world : manifeste et quatre leçons",
   "it": "gravit.world: manifesto e quattro lezioni", "en": "gravit.world: manifesto and four lessons"},
  {"de": "Gravit Education beginnt auf gravit.world: ein Manifest (Zweck, Werte, Integrität) und vier kurze Lektionen über Vertrauen und Prüfung (Knöpfe, Behauptungen, Daten, Signatur), für alle verständlich, ohne Vorkenntnisse.",
   "fr": "Gravit Education commence sur gravit.world : un manifeste (raison d'être, valeurs, intégrité) et quatre courtes leçons sur la confiance et la vérification (boutons, affirmations, données, signature), compréhensibles par tous, sans connaissances préalables.",
   "it": "Gravit Education inizia su gravit.world: un manifesto (scopo, valori, integrità) e quattro brevi lezioni su fiducia e verifica (pulsanti, affermazioni, dati, firma), comprensibili a tutti, senza conoscenze preliminari.",
   "en": "Gravit Education starts on gravit.world: a manifesto (purpose, values, integrity) and four short lessons on trust and checking (buttons, claims, data, signature), for everyone, no prior knowledge needed."},
  L(("Manifest", "https://gravit.world/manifest/"), ("Lessons", "https://gravit.world/lessons/"))),
 ("2026-11-07",
  {"de": "100 Millionen Fälle: Python und Rust entscheiden identisch", "fr": "100 millions de cas : Python et Rust décident à l'identique",
   "it": "100 milioni di casi: Python e Rust decidono in modo identico", "en": "100 million cases: Python and Rust decide identically"},
  {"de": "Vom 6. bis 7. November entschieden die Referenzimplementierung in Python und die Portierung in Rust 100.000.000 Fälle, jeweils ein Testvektor mit ein bis vier zufälligen Veränderungen. Alle 100.000.000 Entscheidungen sind identisch, einschliesslich decision_id; alle acht Ergebnisklassen kommen vor. Jeder Seed lässt sich mit einem Befehl wiederholen.",
   "fr": "Les 6 et 7 novembre, l'implémentation de référence en Python et le portage en Rust ont décidé 100 000 000 de cas, chacun un vecteur de test avec une à quatre modifications aléatoires. Les 100 000 000 de décisions sont identiques, decision_id compris ; les huit classes de résultat apparaissent toutes. Chaque graine peut être rejouée en une commande.",
   "it": "Il 6 e 7 novembre l'implementazione di riferimento in Python e il porting in Rust hanno deciso 100.000.000 di casi, ciascuno un vettore di test con da una a quattro modifiche casuali. Tutte le 100.000.000 decisioni sono identiche, decision_id compreso; compaiono tutte e otto le classi di risultato. Ogni seed si ripete con un solo comando.",
   "en": "On 6 to 7 November the Python reference implementation and the Rust port decided 100,000,000 cases, each a test vector with one to four random changes. All 100,000,000 decisions are identical, decision_id included; all eight outcome classes occur. Any seed can be repeated with one command."},
  L(("difftest-2026-11-07", VR + "/tree/main/reports/difftest-2026-11-07"))),
 ("2026-11-02",
  {"de": "GEVP-12 veröffentlicht: eine bekannte Grenze offen benannt", "fr": "Publication de GEVP-12 : une limite connue nommée ouvertement",
   "it": "Pubblicato GEVP-12: un limite noto dichiarato apertamente", "en": "GEVP-12 published: a known limit stated openly"},
  {"de": "Revision 12 benennt in den Sicherheitsbetrachtungen eine Grenze: Die Herkunft eines Belegs ist selbst angegeben; wer eine Quelle unter neuer Herkunft weitergibt, erzeugt scheinbar eine zweite unabhängige Quelle. Operatoren legen deshalb ihre vorgelagerten Quellen offen. Der Stand der Implementierung ist auf Version 0.7.0 mit 56 Testvektoren aktualisiert, zwei davon für genau diese Grenze.",
   "fr": "La révision 12 nomme une limite dans les considérations de sécurité : la provenance d'une preuve est auto-déclarée ; qui relaie une source sous une nouvelle provenance crée une apparente seconde source indépendante. Les opérateurs déclarent donc leurs sources en amont. L'état de l'implémentation est mis à jour vers la version 0.7.0 avec 56 vecteurs de test, dont deux pour cette limite.",
   "it": "La revisione 12 dichiara un limite nelle considerazioni di sicurezza: la provenienza di una prova è autodichiarata; chi inoltra una fonte con una nuova provenienza crea in apparenza una seconda fonte indipendente. Gli operatori dichiarano quindi le loro fonti a monte. Lo stato dell'implementazione è aggiornato alla versione 0.7.0 con 56 vettori di test, due dei quali per questo limite.",
   "en": "Revision 12 names a limit in its security considerations: the provenance of a record is self-reported; whoever relays a source under a new provenance creates an apparent second independent source. Operators therefore declare their upstream sources. Implementation status is updated to release 0.7.0 with 56 test vectors, two of them for this limit."},
  draft_links("draft-gravit-gevp", "12", {})),
 ("2026-11-01",
  {"de": "Graviteron-00 veröffentlicht: eine Einheit für das Gewicht von Belegen", "fr": "Publication de Graviteron-00 : une unité pour le poids des preuves",
   "it": "Pubblicato Graviteron-00: un'unità per il peso delle prove", "en": "Graviteron-00 published: a unit for the weight of evidence"},
  {"de": "Der Internet-Draft definiert das Graviteron: wie viel signierte, unabhängige Evidenz eine Behauptung stützt oder ihr widerspricht, als Gewicht der Evidenz nach Turing und Good in Dezibans. Er beschreibt die Berechnung, acht Eigenschaften, die jede konforme Implementierung erfüllen muss, ein Anzeigeformat, das nie eine nackte Zahl ist, und Testvektoren. Eine Entscheidungsregel legt er nicht fest. Experimentell.",
   "fr": "L'Internet-Draft définit le Graviteron : combien de preuves signées et indépendantes soutiennent ou contredisent une affirmation, exprimé comme poids de la preuve selon Turing et Good, en décibans. Il décrit le calcul, huit propriétés que toute implémentation conforme doit respecter, un format de lecture qui n'est jamais un nombre nu et des vecteurs de test. Il ne fixe pas de règle de décision. Expérimental.",
   "it": "L'Internet-Draft definisce il Graviteron: quante prove firmate e indipendenti sostengono o contraddicono un'affermazione, espresso come peso dell'evidenza secondo Turing e Good, in deciban. Descrive il calcolo, otto proprietà che ogni implementazione conforme deve rispettare, un formato di lettura che non è mai un numero nudo e vettori di test. Non stabilisce una regola di decisione. Sperimentale.",
   "en": "The Internet-Draft defines the Graviteron: how much signed, independent evidence supports or contradicts a claim, as the weight of evidence of Turing and Good, in decibans. It specifies the computation, eight properties every conforming implementation must satisfy, a reading format that is never a bare number, and test vectors. It does not define a decision rule. Experimental."},
  draft_links("draft-gravit-graviteron", "00", {})),
 ("2026-10-25",
  {"de": "Gravit Verifier 0.7.0", "fr": "Gravit Verifier 0.7.0", "it": "Gravit Verifier 0.7.0", "en": "Gravit Verifier 0.7.0"},
  {"de": "Version 0.7.0 setzt die Befunde einer externen Prüfung von 0.6.0 um: ein integrity_hash je Verified Fact, ausgeschlossene Belege zählen nie, decision_id nach RFC 8785 (JCS), der Schwellenwert wird nie stillschweigend umgewandelt. 54 Testvektoren; Python und Rust stimmen überein.",
   "fr": "La version 0.7.0 applique les constats d'une revue externe de 0.6.0 : un integrity_hash par Verified Fact, les preuves exclues ne comptent jamais, decision_id selon la RFC 8785 (JCS), le seuil n'est jamais converti en silence. 54 vecteurs de test ; Python et Rust concordent.",
   "it": "La versione 0.7.0 applica i rilievi di una revisione esterna della 0.6.0: un integrity_hash per Verified Fact, le prove escluse non contano mai, decision_id secondo RFC 8785 (JCS), la soglia non viene mai convertita in silenzio. 54 vettori di test; Python e Rust concordano.",
   "en": "Release 0.7.0 applies the findings of an external review of 0.6.0: one integrity_hash per Verified Fact, excluded records never count, decision_id over RFC 8785 (JCS), the threshold is never silently coerced. 54 test vectors; Python and Rust agree."},
  L(("v0.7.0", VR + "/releases/tag/v0.7.0"))),
]

# News / activities: newest first. Add entries here; they appear on News and Home.
NEWS = [
    ("2026-10-27", {"de": "Chainlink nachgeprüft: 418 Preisupdates, alle bestätigt", "fr": "Chainlink revérifié : 418 mises à jour de prix, toutes confirmées",
                    "it": "Chainlink riverificato: 418 aggiornamenti di prezzo, tutti confermati", "en": "Chainlink re-checked: 418 price updates, all confirmed"},
     {"de": "Experiment CL-01 prüft jedes Update der Chainlink-Feeds ETH/USD und BTC/USD vom 20. bis 27. Oktober 2026 unabhängig nach, nur aus öffentlichen Daten (Ethereum-Ledger, Coinbase-Kerzen): f+1 Signaturen konfigurierter Operatoren, signierter Bericht gleich Ereignis, Median, Heartbeat, Marktnähe. Ergebnis: 418 von 418 bestätigt, grösste Abweichung zum Markt 0,015 %. Fälschungstests zeigen, dass die Prüfung auch Nein sagt. Kein Audit von Chainlink.",
      "fr": "L'expérience CL-01 revérifie de façon indépendante chaque mise à jour des flux Chainlink ETH/USD et BTC/USD du 20 au 27 octobre 2026, uniquement à partir de données publiques (registre Ethereum, bougies Coinbase) : f+1 signatures d'opérateurs configurés, rapport signé identique à l'événement, médiane, heartbeat, proximité du marché. Résultat : 418 sur 418 confirmées, écart maximal au marché 0,015 %. Des tests de falsification montrent que la vérification sait aussi dire non. Ce n'est pas un audit de Chainlink.",
      "it": "L'esperimento CL-01 riverifica in modo indipendente ogni aggiornamento dei feed Chainlink ETH/USD e BTC/USD dal 20 al 27 ottobre 2026, solo da dati pubblici (registro Ethereum, candele Coinbase): f+1 firme di operatori configurati, report firmato uguale all'evento, mediana, heartbeat, vicinanza al mercato. Risultato: 418 su 418 confermati, scarto massimo dal mercato 0,015 %. I test di manomissione mostrano che la verifica sa anche dire di no. Non è un audit di Chainlink.",
      "en": "Experiment CL-01 independently re-checks every update of the Chainlink ETH/USD and BTC/USD feeds from 20 to 27 October 2026, from public data only (Ethereum ledger, Coinbase candles): f+1 signatures by configured operators, signed report equal to the event, median, heartbeat, closeness to the market. Result: 418 of 418 confirmed, largest distance to the market 0.015 %. Tamper tests show the check can also say no. Not an audit of Chainlink."},
     '<a href="https://github.com/gon-foundation/gravit-chainlink-verification">gravit-chainlink-verification</a>'),
    ("2026-10-23", {"de": "GEVP-11 veröffentlicht: aufgebaut auf SCITT und COSE Receipts", "fr": "Publication de GEVP-11 : fondé sur SCITT et COSE Receipts",
                    "it": "Pubblicato GEVP-11: basato su SCITT e COSE Receipts", "en": "GEVP-11 published: built on SCITT and COSE Receipts"},
     {"de": "Nach der Veröffentlichung von RFC 9943 (SCITT) und RFC 9942 (COSE Receipts) baut Revision 11 auf diesen Standards auf: Jeder Verifier ist ein Issuer, jeder Beleg ein Signed Statement über das geprüfte Artefakt. Geplante Kodierung: COSE_Sign1 mit CWT Claims (RFC 9597) und Ed25519 (RFC 9864), nur mit bestehenden IANA Registrierungen. Die Kodierung ist beschrieben, noch nicht implementiert.",
      "fr": "Après la publication des RFC 9943 (SCITT) et RFC 9942 (COSE Receipts), la révision 11 s'appuie sur ces standards : chaque vérificateur est un Issuer, chaque preuve un Signed Statement sur l'artefact évalué. Encodage prévu : COSE_Sign1 avec CWT Claims (RFC 9597) et Ed25519 (RFC 9864), uniquement avec des enregistrements IANA existants. L'encodage est décrit, pas encore implémenté.",
      "it": "Dopo la pubblicazione di RFC 9943 (SCITT) e RFC 9942 (COSE Receipts), la revisione 11 si basa su questi standard: ogni verificatore è un Issuer, ogni prova un Signed Statement sull'artefatto valutato. Codifica prevista: COSE_Sign1 con CWT Claims (RFC 9597) ed Ed25519 (RFC 9864), solo con registrazioni IANA esistenti. La codifica è descritta, non ancora implementata.",
      "en": "With RFC 9943 (SCITT) and RFC 9942 (COSE Receipts) now published, revision 11 builds on them: each verifier is an Issuer, each record a Signed Statement about the artifact under evaluation. Planned encoding: COSE_Sign1 with CWT Claims (RFC 9597) and Ed25519 (RFC 9864), using only existing IANA registrations. The encoding is described, not yet implemented."},
     draft_links("draft-gravit-gevp", "11", {})),
    ("2026-10-22", {"de": "GEVP-10 veröffentlicht: Sicherheitseigenschaften", "fr": "Publication de GEVP-10 : propriétés de sûreté",
                    "it": "Pubblicato GEVP-10: proprietà di sicurezza", "en": "GEVP-10 published: safety properties"},
     {"de": "Revision 10 ergänzt Sicherheitseigenschaften mit Fehlerparameter t, Fälschungsschranke und Veto bei Widerspruch, den Bezug zur RATS Architektur, Zeitgrenzen durch unabhängige Zeitstempeldienste und ein Datenmodell in CDDL.",
      "fr": "La révision 10 ajoute des propriétés de sûreté avec un paramètre de fautes t, une borne de falsification et un veto en cas de contradiction, le lien avec l'architecture RATS, des bornes temporelles par des services d'horodatage indépendants et un modèle de données en CDDL.",
      "it": "La revisione 10 aggiunge proprietà di sicurezza con parametro di guasto t, limite di falsificazione e veto in caso di contraddizione, il rapporto con l'architettura RATS, limiti temporali tramite servizi di marcatura temporale indipendenti e un modello di dati in CDDL.",
      "en": "Revision 10 adds safety properties with a fault parameter t, a forgery bound and a contradiction veto, the relation to the RATS architecture, time bounds from independent time-stamp authorities and a data model in CDDL."},
     draft_links("draft-gravit-gevp", "10", {})),
    ("2026-10-13", {"de": "GEVP-09 veröffentlicht: vollständige Spezifikation", "fr": "Publication de GEVP-09 : spécification complète",
                    "it": "Pubblicato GEVP-09: specifica completa", "en": "GEVP-09 published: a complete specification"},
     {"de": "Revision 09 beschreibt das Protokoll so genau wie die Referenzimplementierung v0.6.0: Format und Signatur der Belege, das signierte Ergebnis (wahr, falsch, kein Urteil), das Register mit Schwellenwert der Root-Schlüssel, die reproduzierbare Entscheidung und signierte Quittungen für die Prüfung ohne Vertrauen in den Dienst. Unser Ziel: die Veröffentlichung als RFC.",
      "fr": "La révision 09 décrit le protocole aussi précisément que l'implémentation de référence v0.6.0 : format et signature des preuves, résultat signé (vrai, faux, sans verdict), registre accepté sous un seuil de clés racines, décision reproductible et reçus signés permettant un audit sans faire confiance au service. Notre objectif : la publication en tant que RFC.",
      "it": "La revisione 09 descrive il protocollo con la stessa precisione dell'implementazione di riferimento v0.6.0: formato e firma delle prove, risultato firmato (vero, falso, nessun verdetto), registro accettato sotto una soglia di chiavi radice, decisione riproducibile e ricevute firmate per un audit senza fidarsi del servizio. Il nostro obiettivo: la pubblicazione come RFC.",
      "en": "Revision 09 specifies the protocol as precisely as the reference implementation v0.6.0: the format and signature of evidence records, the signed result (true, false, no verdict), a registry accepted under a threshold of root keys, a reproducible decision record and signed receipts that let an auditor check decisions without trusting the service. Our goal: publication as an RFC."},
     draft_links("draft-gravit-gevp", "09", {})),
    ("2026-10-12", {"de": "GEVP-08 veröffentlicht: Korrektur", "fr": "Publication de GEVP-08 : correction",
                    "it": "Pubblicato GEVP-08: correzione", "en": "GEVP-08 published: a correction"},
     {"de": "Revision 08 ersetzt die nicht reproduzierbaren Kalibrierungszahlen früherer Fassungen durch reproduzierbare Ergebnisse; der Schwellenwert 0,73 wird nicht mehr empfohlen. Die früheren Zahlen bleiben dokumentiert.",
      "fr": "La révision 08 remplace les chiffres de calibrage non reproductibles des versions antérieures par des résultats reproductibles ; le seuil de 0,73 n'est plus recommandé. Les anciens chiffres restent documentés.",
      "it": "La revisione 08 sostituisce i dati di calibrazione non riproducibili delle versioni precedenti con risultati riproducibili; la soglia 0,73 non è più raccomandata. I dati precedenti restano documentati.",
      "en": "Revision 08 replaces the unreproducible calibration figures of earlier revisions with reproducible results; the 0.73 threshold is no longer recommended. The earlier figures remain on record."},
     draft_links("draft-gravit-gevp", "08", {})),
    ("2026-09-03", {"de": "Zwei-Spur-Architektur: GEVP-07 und VEDS-00", "fr": "Architecture à deux voies : GEVP-07 et VEDS-00",
                    "it": "Architettura a due binari: GEVP-07 e VEDS-00", "en": "Two-track architecture: GEVP-07 and VEDS-00"},
     {"de": "GEVP beschreibt, wie verifiziert wird; VEDS, was eine verifizierte Entscheidung garantieren muss – mit Bezug auf Art. 50 EU AI Act.",
      "fr": "GEVP décrit comment vérifier ; VEDS, ce qu'une décision vérifiée doit garantir – en lien avec l'art. 50 de l'AI Act de l'UE.",
      "it": "GEVP descrive come verificare; VEDS, che cosa deve garantire una decisione verificata – con riferimento all'art. 50 dell'AI Act UE.",
      "en": "GEVP describes how to verify; VEDS what a verified decision must guarantee – with reference to Art. 50 of the EU AI Act."},
     f'<a href="{LINKEDIN["two-track"]}">LinkedIn</a>'),
    ("2026-08-12", {"de": "GEVP-07 veröffentlicht", "fr": "Publication de GEVP-07", "it": "Pubblicato GEVP-07", "en": "GEVP-07 published"},
     {"de": "Revision 07 des Gravit Epistemic Verification Protocol als IETF Internet-Draft.",
      "fr": "Révision 07 du Gravit Epistemic Verification Protocol publiée comme Internet-Draft de l'IETF.",
      "it": "Revisione 07 del Gravit Epistemic Verification Protocol pubblicata come Internet-Draft dell'IETF.",
      "en": "Revision 07 of the Gravit Epistemic Verification Protocol published as an IETF Internet-Draft."}, draft_links("draft-gravit-gevp", "07", {})),
    ("2026-08-09", {"de": "VEDS-00 veröffentlicht", "fr": "Publication de VEDS-00", "it": "Pubblicato VEDS-00", "en": "VEDS-00 published"},
     {"de": "Erste Fassung des Standards für verifizierbare epistemische Entscheidungen als IETF Internet-Draft.",
      "fr": "Première version du standard de décision épistémique vérifiable publiée comme Internet-Draft de l'IETF.",
      "it": "Prima versione dello standard per decisioni epistemiche verificabili pubblicata come Internet-Draft dell'IETF.",
      "en": "First version of the verifiable epistemic decision standard published as an IETF Internet-Draft."}, draft_links("draft-gravit-verifiable-epistemic-decision", "00", {})),
    ("2026-08-05", {"de": "GEVP-06 veröffentlicht", "fr": "Publication de GEVP-06", "it": "Pubblicato GEVP-06", "en": "GEVP-06 published"},
     {"de": "Revision 06 des Gravit Epistemic Verification Protocol als IETF Internet-Draft.",
      "fr": "Révision 06 du Gravit Epistemic Verification Protocol publiée comme Internet-Draft de l'IETF.",
      "it": "Revisione 06 del Gravit Epistemic Verification Protocol pubblicata come Internet-Draft dell'IETF.",
      "en": "Revision 06 of the Gravit Epistemic Verification Protocol published as an IETF Internet-Draft."},
     draft_links("draft-gravit-gevp", "06", {"LinkedIn": LINKEDIN["gevp-06"]})),
    ("2026-07-29", {"de": "Öffentliches Testnet von Gravit Core angekündigt", "fr": "Annonce du testnet public de Gravit Core",
                    "it": "Annunciato il testnet pubblico di Gravit Core", "en": "Public testnet of Gravit Core announced"},
     {"de": "Ankündigung des öffentlichen Testnets (gestartet am 25.07.2026).",
      "fr": "Annonce du testnet public (lancé le 25.07.2026).",
      "it": "Annuncio del testnet pubblico (avviato il 25.07.2026).",
      "en": "Announcement of the public testnet (launched on 25 July 2026)."},
     f'<a href="{LINKEDIN["testnet"]}">LinkedIn</a>'),
    ("2026-07-24", {"de": "GEVP-04 veröffentlicht", "fr": "Publication de GEVP-04", "it": "Pubblicato GEVP-04", "en": "GEVP-04 published"},
     {"de": "Revision 04 des Gravit Epistemic Verification Protocol als IETF Internet-Draft.",
      "fr": "Révision 04 du Gravit Epistemic Verification Protocol publiée comme Internet-Draft de l'IETF.",
      "it": "Revisione 04 del Gravit Epistemic Verification Protocol pubblicata come Internet-Draft dell'IETF.",
      "en": "Revision 04 of the Gravit Epistemic Verification Protocol published as an IETF Internet-Draft."},
     draft_links("draft-gravit-gevp", "04", {"LinkedIn": LINKEDIN["gevp-04"]})),
    ("2026-07-21", {"de": "VCP-01 veröffentlicht", "fr": "Publication de VCP-01", "it": "Pubblicato VCP-01", "en": "VCP-01 published"},
     {"de": "Revision 01 des Verifiable Convergence Protocol als IETF Internet-Draft.",
      "fr": "Révision 01 du Verifiable Convergence Protocol publiée comme Internet-Draft de l'IETF.",
      "it": "Revisione 01 del Verifiable Convergence Protocol pubblicata come Internet-Draft dell'IETF.",
      "en": "Revision 01 of the Verifiable Convergence Protocol published as an IETF Internet-Draft."}, draft_links("draft-gravit-vcp", "01", {})),
]
PAGES["news"] = {
    "title": LABELS["news"],
    "tagline": {"de": "Tätigkeiten und Veranstaltungen", "fr": "Activités et événements", "it": "Attività ed eventi", "en": "Activities and events"},
    "body": {l: "{news}" for l in LANGS},
}

PAGES["membership"] = {
    "title": LABELS["membership"],
    "tagline": {"de": "Mitglied werden", "fr": "Devenir membre", "it": "Diventare membro", "en": "Becoming a member"},
    "body": {
        "de": f"""<p>Mitglied können natürliche und juristische Personen werden, die den Zweck des Vereins unterstützen.
Über die Aufnahme entscheidet der Vorstand. Jedes Mitglied hat in der Vereinsversammlung eine Stimme.</p>
<p>Der Austritt ist jederzeit durch schriftliche Erklärung an den Vorstand möglich. Ein Ausschluss ist nur bei erheblichem
Verstoss gegen Zweck oder Pflichten und nach Anhörung möglich. Mitglieder haben keinen Anspruch auf das Vereinsvermögen.</p>
<p>Aufnahmegesuche über das <a href="/contact/">Kontaktformular</a></p>""",
        "fr": f"""<p>Peuvent devenir membres les personnes physiques et morales qui soutiennent le but de l'association.
Le comité décide de l'admission. Chaque membre dispose d'une voix à l'assemblée générale.</p>
<p>La démission est possible en tout temps par déclaration écrite au comité. Une exclusion n'est possible qu'en cas de
violation grave du but ou des obligations, après audition. Les membres n'ont aucun droit sur le patrimoine de l'association.</p>
<p>Demandes d'admission : par le <a href="/contact/">formulaire de contact</a></p>""",
        "it": f"""<p>Possono diventare membri le persone fisiche e giuridiche che sostengono lo scopo dell'associazione.
Il comitato decide sull'ammissione. Ogni membro dispone di un voto nell'assemblea dei soci.</p>
<p>Il recesso è possibile in ogni momento con dichiarazione scritta al comitato. L'esclusione è possibile solo in caso di
grave violazione dello scopo o degli obblighi, previa audizione. I membri non hanno diritti sul patrimonio dell'associazione.</p>
<p>Domande di ammissione: tramite il <a href="/contact/">modulo di contatto</a></p>""",
        "en": f"""<p>Natural and legal persons who support the association's purpose may become members. The Board decides on
admission. Each member has one vote at the General Assembly.</p>
<p>Members may resign at any time by written notice to the Board. Exclusion is possible only for serious breaches of the
purpose or duties, after a hearing. Members have no claim on the association's assets.</p>
<p>Applications through the <a href="/contact/">contact form</a></p>"""},
}

PAGES["transparency"] = {
    "title": LABELS["transparency"],
    "tagline": {"de": "Nachvollziehbarkeit", "fr": "Traçabilité", "it": "Tracciabilità", "en": "Accountability"},
    "body": {
        "de": """<ul>
<li>Die Statuten und die Grundsätze der Governance sind öffentlich.</li>
<li>Nach jedem Geschäftsjahr wird ein Tätigkeitsbericht veröffentlicht.</li>
<li>Sämtliche Mittel sind unwiderruflich dem gemeinnützigen Zweck gewidmet; Ausschüttungen an Mitglieder, Gründer oder Vorstand sind ausgeschlossen.</li>
<li>Interessenkonflikte werden offengelegt; Vergütungen und Spesen sind reglementiert und werden dokumentiert.</li>
<li>Bei Auflösung geht das verbleibende Vermögen an eine steuerbefreite Institution in der Schweiz mit gleichem oder ähnlichem Zweck.</li>
</ul>
<h2 id="record">Öffentliches Register</h2>
<p>Alles, was wir veröffentlichen und ändern, wird öffentlich festgehalten, wie Code: <a href="https://github.com/gon-foundation">github.com/gon-foundation</a>.</p>
<ul>
<li>Jede Änderung kommt als Pull Request, mit Begründung, und bleibt sichtbar, ob sie angenommen wird oder nicht.</li>
<li>Nichts wird umgeschrieben. Fehler werden korrigiert, indem eine Korrektur hinzugefügt wird (<a href="https://github.com/gon-foundation/history-keeper">History Keeper</a>).</li>
<li>Kandidaten für künftige Protokolle und Infrastrukturen werden auf demselben Weg vorgeschlagen, mit Testfällen.</li>
</ul>
<p>Das Ziel reicht zurück ins Jahr 2015 und zu Decipial, einer Sammlung dezentraler Prinzipien. Methoden und Technologien haben sich verändert, das Ziel nicht: Information und geschützte Information für jeden Menschen zugänglich zu machen und sie zu hüten. „Die Würde des Menschen ist unantastbar.“ (Grundgesetz, Artikel 1).</p>
<h2 id="standards">Sicherheit und Standards</h2>
<p>Unsere Werkzeuge beruhen auf offenen, veröffentlichten Standards. Wir sagen genau, welche, und wie weit wir sind. Nichts davon ist eine Zertifizierung.</p>
<ul>
<li><strong>In Gebrauch:</strong> Signaturen Ed25519 (RFC 8032); Fingerabdrücke SHA-256 und SHA3-256 (FIPS 180-4, FIPS 202); öffentliches Belegprotokoll mit Merkle-Bäumen (RFC 9162); Zeitstempel von drei unabhängigen Stellen (RFC 3161); Verbindungen mit dem postquantensicheren Schlüsselaustausch ML-KEM (NIST FIPS 203).</li>
<li><strong>In Arbeit:</strong> postquantensichere Signaturen ML-DSA (NIST FIPS 204) als zweite Signatur neben Ed25519.</li>
<li><strong>Geplant:</strong> hashbasierte Signaturen SLH-DSA (NIST FIPS 205) für langlebige Nachweise.</li>
</ul>
<p>Signaturen von heute müssen noch in Jahrzehnten prüfbar sein. Deshalb stellen wir schrittweise und mit öffentlichen Testvektoren auf die neuen Standards des NIST um. Unsere Protokolle sind Internet-Drafts bei der IETF; die Arbeit des NIST zu postquantensicherer Kryptografie und zur Sicherheit von KI-Agenten verfolgen wir und werden uns an öffentlichen Konsultationen beteiligen. Wir sind mit dem NIST nicht verbunden und werden von ihm nicht empfohlen. Aktueller Stand: <a href="https://gravitverifier.space/#standards">gravitverifier.space</a>.</p>""",
        "fr": """<ul>
<li>Les statuts et les principes de gouvernance sont publics.</li>
<li>Un rapport d'activité est publié après chaque exercice.</li>
<li>Tous les moyens sont affectés irrévocablement au but d'utilité publique ; aucune distribution aux membres, fondateurs ou membres du comité.</li>
<li>Les conflits d'intérêts sont déclarés ; rémunérations et frais sont réglementés et documentés.</li>
<li>En cas de dissolution, le patrimoine restant revient à une institution suisse exonérée d'impôt ayant un but identique ou similaire.</li>
</ul>
<h2 id="record">Registre public</h2>
<p>Tout ce que nous publions et modifions est consigné publiquement, comme du code : <a href="https://github.com/gon-foundation">github.com/gon-foundation</a>.</p>
<ul>
<li>Chaque modification arrive par une pull request, avec sa raison, et reste visible, qu'elle soit acceptée ou non.</li>
<li>Rien n'est réécrit. Les erreurs sont corrigées en ajoutant une correction (<a href="https://github.com/gon-foundation/history-keeper">History Keeper</a>).</li>
<li>Les candidats aux futurs protocoles et infrastructures sont proposés de la même manière, avec des cas de test.</li>
</ul>
<p>Le but remonte à 2015 et à Decipial, un ensemble de principes décentralisés. Les méthodes et les technologies ont changé, le but non : rendre l'information, y compris l'information protégée, accessible à chaque personne et la garder. « La dignité de l'être humain est intangible. » (Loi fondamentale allemande, article 1).</p>
<h2 id="standards">Sécurité et normes</h2>
<p>Nos outils reposent sur des normes ouvertes et publiées. Nous disons exactement lesquelles, et où nous en sommes. Rien de ceci n'est une certification.</p>
<ul>
<li><strong>En usage :</strong> signatures Ed25519 (RFC 8032) ; empreintes SHA-256 et SHA3-256 (FIPS 180-4, FIPS 202) ; journal public des reçus en arbres de Merkle (RFC 9162) ; horodatage par trois autorités indépendantes (RFC 3161) ; connexions avec l'échange de clés post quantique ML-KEM (NIST FIPS 203).</li>
<li><strong>En cours :</strong> signatures post quantiques ML-DSA (NIST FIPS 204), en seconde signature à côté d'Ed25519.</li>
<li><strong>Prévu :</strong> signatures fondées sur le hachage SLH-DSA (NIST FIPS 205) pour les preuves à long terme.</li>
</ul>
<p>Les signatures d'aujourd'hui doivent rester vérifiables dans des décennies. Nous passons donc pas à pas, avec des vecteurs de test publics, aux nouvelles normes du NIST. Nos protocoles sont des Internet-Drafts à l'IETF ; nous suivons les travaux du NIST sur la cryptographie post quantique et la sécurité des agents d'IA et participerons à ses consultations publiques. Nous ne sommes ni liés au NIST ni recommandés par lui. État actuel : <a href="https://gravitverifier.space/#standards">gravitverifier.space</a>.</p>""",
        "it": """<ul>
<li>Lo statuto e i principi di governance sono pubblici.</li>
<li>Dopo ogni esercizio viene pubblicato un rapporto di attività.</li>
<li>Tutti i mezzi sono destinati irrevocabilmente allo scopo di pubblica utilità; nessuna distribuzione a membri, fondatori o membri del comitato.</li>
<li>I conflitti di interesse sono dichiarati; retribuzioni e spese sono regolamentate e documentate.</li>
<li>In caso di scioglimento il patrimonio residuo va a un'istituzione svizzera esente da imposte con scopo uguale o simile.</li>
</ul>
<h2 id="record">Registro pubblico</h2>
<p>Tutto ciò che pubblichiamo e modifichiamo è registrato pubblicamente, come il codice: <a href="https://github.com/gon-foundation">github.com/gon-foundation</a>.</p>
<ul>
<li>Ogni modifica arriva come pull request, con il suo motivo, e resta visibile, che sia accolta o no.</li>
<li>Nulla viene riscritto. Gli errori si correggono aggiungendo una correzione (<a href="https://github.com/gon-foundation/history-keeper">History Keeper</a>).</li>
<li>I candidati per futuri protocolli e infrastrutture sono proposti allo stesso modo, con casi di test.</li>
</ul>
<p>Lo scopo risale al 2015 e a Decipial, un insieme di principi decentralizzati. Metodi e tecnologie sono cambiati, lo scopo no: rendere l'informazione, anche quella protetta, accessibile a ogni persona e custodirla. «La dignità dell'uomo è intangibile.» (Legge fondamentale tedesca, articolo 1).</p>
<h2 id="standards">Sicurezza e standard</h2>
<p>I nostri strumenti si basano su standard aperti e pubblicati. Diciamo esattamente quali, e a che punto siamo. Nulla di ciò è una certificazione.</p>
<ul>
<li><strong>In uso:</strong> firme Ed25519 (RFC 8032); impronte SHA-256 e SHA3-256 (FIPS 180-4, FIPS 202); registro pubblico delle ricevute con alberi di Merkle (RFC 9162); marche temporali di tre autorità indipendenti (RFC 3161); connessioni con lo scambio di chiavi post quantistico ML-KEM (NIST FIPS 203).</li>
<li><strong>In corso:</strong> firme post quantistiche ML-DSA (NIST FIPS 204) come seconda firma accanto a Ed25519.</li>
<li><strong>Previsto:</strong> firme basate su hash SLH-DSA (NIST FIPS 205) per prove a lungo termine.</li>
</ul>
<p>Le firme di oggi devono restare verificabili per decenni. Per questo passiamo gradualmente, con vettori di test pubblici, ai nuovi standard del NIST. I nostri protocolli sono Internet-Draft presso l'IETF; seguiamo il lavoro del NIST sulla crittografia post quantistica e sulla sicurezza degli agenti di IA e parteciperemo alle sue consultazioni pubbliche. Non siamo affiliati al NIST né da esso raccomandati. Stato attuale: <a href="https://gravitverifier.space/#standards">gravitverifier.space</a>.</p>""",
        "en": """<ul>
<li>The statutes and governance principles are public.</li>
<li>An activity report is published after each financial year.</li>
<li>All funds are irrevocably dedicated to the non-profit purpose; no distributions to members, founders or Board members.</li>
<li>Conflicts of interest are disclosed; remuneration and expenses are regulated and documented.</li>
<li>On dissolution, remaining assets go to a tax-exempt Swiss institution with the same or a similar purpose.</li>
</ul>
<h2 id="record">Public record</h2>
<p>Everything we publish and change is recorded in public, like code: <a href="https://github.com/gon-foundation">github.com/gon-foundation</a>.</p>
<ul>
<li>Every change comes as a pull request, with its reason, and stays visible whether it is accepted or not.</li>
<li>Nothing is rewritten. Mistakes are corrected by adding a correction (<a href="https://github.com/gon-foundation/history-keeper">History Keeper</a>).</li>
<li>Candidates for future protocols and infrastructures are proposed the same way, with test cases.</li>
</ul>
<p>The aim goes back to 2015 and Decipial, a set of decentralised principles. Methods and technologies have changed, the aim has not: to make information, including protected information, accessible to every person and to guard it. "Human dignity shall be inviolable." (German Basic Law, Article 1).</p>
<h2 id="standards">Security and standards</h2>
<p>Our tools build on open, published standards. We say exactly which ones, and how far we are. Nothing here is a certification.</p>
<ul>
<li><strong>In use:</strong> Ed25519 signatures (RFC 8032); SHA-256 and SHA3-256 fingerprints (FIPS 180-4, FIPS 202); a public receipt log with Merkle trees (RFC 9162); timestamps from three independent authorities (RFC 3161); connections with the post quantum key exchange ML-KEM (NIST FIPS 203).</li>
<li><strong>In progress:</strong> post quantum signatures ML-DSA (NIST FIPS 204) as a second signature next to Ed25519.</li>
<li><strong>Planned:</strong> hash based signatures SLH-DSA (NIST FIPS 205) for long term proofs.</li>
</ul>
<p>Signatures made today must still be checkable in decades. So we are moving to NIST's new standards step by step, with public test vectors. Our protocols are Internet-Drafts at the IETF; we follow NIST's work on post quantum cryptography and on the security of AI agents and will take part in its public comment periods. We are not affiliated with or endorsed by NIST. Live status: <a href="https://gravitverifier.space/#standards">gravitverifier.space</a>.</p>"""},
}

PAGES["contact"] = {
    "title": LABELS["contact"],
    "tagline": {"de": "Gravit Open Network Foundation", "fr": "Gravit Open Network Foundation",
                "it": "Gravit Open Network Foundation", "en": "Gravit Open Network Foundation"},
    "body": {l: f'<p>{COMMON["address"][l]}</p>\n<p><a href="/contact/">{CONTACT_LABEL[l]}</a></p>' for l in LANGS},
}

IMPRESSUM = {
    "de": ("Verein nach Schweizer Recht", "Sitz", "Zürich, Schweiz", "Rechtsdomizil", "Vertretung", "Vorstand",
           "Kontakt", "Web", "Verantwortlich für den Inhalt"),
    "fr": ("Association de droit suisse", "Siège", "Zurich, Suisse", "Domicile juridique", "Représentation", "Comité",
           "Contact", "Site Internet", "Responsable du contenu"),
    "it": ("Associazione di diritto svizzero", "Sede", "Zurigo, Svizzera", "Domicilio legale", "Rappresentanza",
           "Comitato direttivo", "Contatto", "Sito web", "Responsabile dei contenuti"),
}


def impressum_body(l):
    form, sitz_l, sitz, dom_l, rep_l, board_l, k_l, w_l, r_l = IMPRESSUM[l]
    names = "<br>".join(n for _, n, _ in BOARD)
    return f"""<p><strong>Gravit Open Network Foundation</strong><br>{form}</p>
<dl class="facts">
  <dt>{sitz_l}</dt><dd>{sitz}</dd>
  <dt>{dom_l}</dt><dd>{COMMON["address"][l]}</dd>
  <dt>{rep_l}</dt><dd>{names}<br><em>{board_l}</em></dd>
  <dt>{k_l}</dt><dd>{EMAIL_SHOWN} · <a href="/contact/">{CONTACT_LABEL[l]}</a></dd>
  <dt>{w_l}</dt><dd>https://gon.foundation</dd>
  <dt>{r_l}</dt><dd>Gravit Open Network Foundation, Dr. Alex Konviser</dd>
</dl>"""


PAGES["impressum"] = {
    "title": LABELS["impressum"],
    "tagline": COMMON["legal_form"],
    "langs": ["de", "fr", "it"],  # Impressum only in the three Swiss languages
    "body": {l: impressum_body(l) for l in ["de", "fr", "it"]},
}

PAGES["privacy"] = {
    "title": LABELS["privacy"],
    "tagline": {"de": "Datenschutzerklärung", "fr": "Déclaration de protection des données",
                "it": "Informativa sulla protezione dei dati", "en": "Privacy notice"},
    "body": {
        "de": f"""<p>Verantwortlich: Gravit Open Network Foundation, Dufourstrasse 56, 8008 Zürich, {EMAIL_SHOWN}.</p>
<h2>Besuch der Website</h2>
<p>Die Website wird bei Hostpoint AG in der Schweiz betrieben. Beim Aufruf speichert der Server technisch notwendige Daten
(IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browsertyp) in Protokolldateien, um den Betrieb und die Sicherheit zu
gewährleisten. Diese Daten werden nicht mit anderen Daten zusammengeführt und nach kurzer Zeit gelöscht.</p>
<p>Die Website verwendet keine Cookies, kein Tracking, keine Analysedienste und bindet keine Inhalte Dritter ein.</p>
<h2>Kontakt per E-Mail</h2>
<p>Wenn Sie uns schreiben, verwenden wir Ihre Angaben nur zur Bearbeitung Ihrer Anfrage.</p>
<h2>Ihre Rechte</h2>
<p>Nach dem Schweizer Datenschutzgesetz (DSG) können Sie Auskunft über Ihre Daten verlangen sowie deren Berichtigung oder
Löschung. Wenden Sie sich dazu an die oben genannte Adresse.</p>""",
        "fr": f"""<p>Responsable : Gravit Open Network Foundation, Dufourstrasse 56, 8008 Zurich, {EMAIL_SHOWN}.</p>
<h2>Consultation du site</h2>
<p>Le site est hébergé par Hostpoint AG en Suisse. Lors de chaque consultation, le serveur enregistre des données techniquement
nécessaires (adresse IP, date et heure, page consultée, type de navigateur) dans des fichiers journaux, afin d'assurer le
fonctionnement et la sécurité. Ces données ne sont pas combinées avec d'autres données et sont supprimées après une courte durée.</p>
<p>Le site n'utilise ni cookies, ni suivi, ni services d'analyse, et n'intègre aucun contenu de tiers.</p>
<h2>Contact par e-mail</h2>
<p>Si vous nous écrivez, vos données sont utilisées uniquement pour traiter votre demande.</p>
<h2>Vos droits</h2>
<p>Selon la loi suisse sur la protection des données (LPD), vous pouvez demander l'accès à vos données ainsi que leur
rectification ou leur effacement en vous adressant à l'adresse ci-dessus.</p>""",
        "it": f"""<p>Titolare: Gravit Open Network Foundation, Dufourstrasse 56, 8008 Zurigo, {EMAIL_SHOWN}.</p>
<h2>Visita del sito</h2>
<p>Il sito è ospitato da Hostpoint AG in Svizzera. A ogni accesso il server registra dati tecnicamente necessari (indirizzo
IP, data e ora, pagina visitata, tipo di browser) in file di log, per garantirne il funzionamento e la sicurezza. Questi dati
non vengono combinati con altri dati e sono cancellati dopo breve tempo.</p>
<p>Il sito non utilizza cookie, tracciamento o servizi di analisi e non integra contenuti di terzi.</p>
<h2>Contatto via e-mail</h2>
<p>Se ci scrive, i suoi dati sono usati solo per evadere la richiesta.</p>
<h2>I suoi diritti</h2>
<p>In base alla legge svizzera sulla protezione dei dati (LPD) può chiedere l'accesso ai suoi dati, nonché la loro rettifica
o cancellazione, scrivendo all'indirizzo sopra indicato.</p>""",
        "en": f"""<p>Controller: Gravit Open Network Foundation, Dufourstrasse 56, 8008 Zürich, Switzerland, {EMAIL_SHOWN}.</p>
<h2>Visiting this website</h2>
<p>The website is hosted by Hostpoint AG in Switzerland. On each visit the server stores technically necessary data (IP
address, date and time, page requested, browser type) in log files to keep the site running and secure. This data is not
combined with other data and is deleted after a short period.</p>
<p>The website uses no cookies, no tracking and no analytics, and embeds no third-party content.</p>
<h2>Contacting us by e-mail</h2>
<p>If you write to us, we use your details only to handle your request.</p>
<h2>Your rights</h2>
<p>Under the Swiss Federal Act on Data Protection (FADP) you may request access to, correction or deletion of your data
by writing to the address above.</p>"""},
}

# ── principle (home page, under the intro) ───────────────────────────────
GROVER = "https://github.com/gon-foundation/gravit-grover"
HISTORY_KEEPER = "https://github.com/gon-foundation/history-keeper"
PRINCIPLE = {
    "de": {
        "title": "Verifikation",
        "lead": "Seit mehr als zweihundert Jahren ist Verifikation der entscheidende Faktor des Fortschritts, "
                "in Wissenschaft, Recht und Finanzwesen und heute in der künstlichen Intelligenz.",
        "body": f'In Gravit Open Network trägt jedes Ereignis einen Zeitstempel. Der <a href="{HISTORY_KEEPER}">History Keeper</a> '
                "bewahrt jedes Ereignis in einem Protokoll, das nur ergänzt und von niemandem umgeschrieben werden kann. "
                f'Ereignisse werden nach ihren Parametern klassifiziert (<a href="{GROVER}">Gower-Ähnlichkeit</a>), konsistente '
                f'Hypothesen werden verstärkt (nach dem Vorbild des <a href="{GROVER}">Grover-Algorithmus</a>), und durch die '
                "Konvergenz unabhängiger Belege wird als Wahrheit festgestellt, was der Verifikation standhält. Wie Gödel gezeigt hat, "
                "kann kein hinreichend mächtiges formales System jede in ihm formulierbare Wahrheit beweisen, deshalb wird Wahrheit "
                "nie einfach erklärt, sondern durch Verifikation fortlaufend erhalten.",
        "truth": "Jeder hat seine eigene Sicht der Dinge. Die Wahrheit ist eine.",
        "quote": "Ein Symbol lässt sich leicht auf Hochglanz polieren. Geschichte lässt sich nicht auslöschen.",
        "method": 'Wir arbeiten so, wie wir es erklären. In unserer eigenen Forschung, in Laborumgebungen, auf der Suche nach tragfähigen Theorien und nach der Konvergenz unterschiedlicher Faktoren, wenden wir genau die Methoden an, die wir vorschlagen, und keine anderen: Jedes Ergebnis trägt seinen Zeitstempel und seine Geschichte, und jede Aussage muss durch Code reproduzierbar sein. So prüfen wir an uns selbst, was wir der Menschheit anbieten.',
        "verify": 'Jeder muss jederzeit selbst überprüfen können, was wir bewiesen, begründet und veröffentlicht haben, ohne uns zu fragen und ohne uns vertrauen zu müssen.',
        "amodei": 'Denselben Gedanken, unabhängige Überprüfung durch Dritte, formuliert Dario Amodei, CEO von Anthropic, in <a href="https://darioamodei.com/post/we-must-pace-the-frontier"><em>We Must Pace the Frontier</em></a> (September 2026): „it seems vital to have a neutral third party who can actually see the details“, „the public deserves to know what is going on.“',
        "purpose": "Unser Ziel ist es, gemeinsam mit unseren Mitstreitern bleibende Werte für künftige Generationen zu schaffen. "
                   "Weil wir es erklären, sind wir verpflichtet, es zu erfüllen.",
    },
    "fr": {
        "title": "Vérification",
        "lead": "Depuis plus de deux cents ans, la vérification est le facteur décisif du progrès, "
                "dans la science, le droit, la finance et aujourd'hui l'intelligence artificielle.",
        "body": f'Dans Gravit Open Network, chaque événement porte un horodatage. Le <a href="{HISTORY_KEEPER}">History Keeper</a> '
                "conserve chaque événement dans un registre que l'on peut seulement compléter et que personne ne peut réécrire. "
                f'Les événements sont classés selon leurs paramètres (<a href="{GROVER}">similarité de Gower</a>), les hypothèses '
                f'cohérentes sont amplifiées (sur le modèle de l\'<a href="{GROVER}">algorithme de Grover</a>) et, par la convergence '
                "de preuves indépendantes, ce qui résiste à la vérification est établi comme vérité. Comme l'a montré Gödel, aucun "
                "système formel suffisamment puissant ne peut démontrer toutes les vérités qu'il peut exprimer : c'est pourquoi la "
                "vérité n'est jamais simplement déclarée, mais maintenue en permanence par la vérification.",
        "truth": "Chacun a sa propre version des faits. La vérité est une.",
        "quote": "Un symbole se polit facilement jusqu'à briller. L'histoire ne peut pas être effacée.",
        "method": "Nous travaillons comme nous le déclarons. Dans notre propre recherche, dans des environnements de laboratoire, en quête de théories solides et de convergences entre différents facteurs, nous appliquons exactement les méthodes que nous proposons, et aucune autre : chaque résultat porte son horodatage et son histoire, et chaque affirmation doit être reproductible par le code. Ainsi, nous éprouvons sur nous-mêmes ce que nous proposons à l'humanité.",
        "verify": 'Chacun doit pouvoir vérifier à tout moment, par lui-même, ce que nous avons démontré, justifié et publié, sans nous le demander et sans devoir nous faire confiance.',
        "amodei": 'La même idée, la vérification indépendante par un tiers, est formulée par Dario Amodei, CEO d\'Anthropic, dans <a href="https://darioamodei.com/post/we-must-pace-the-frontier"><em>We Must Pace the Frontier</em></a> (septembre 2026) : « it seems vital to have a neutral third party who can actually see the details », « the public deserves to know what is going on. »',
        "purpose": "Notre but, avec nos compagnons de route, est de créer une valeur durable pour les générations futures. "
                   "Parce que nous le déclarons, nous sommes tenus de l'accomplir.",
    },
    "it": {
        "title": "Verifica",
        "lead": "Da oltre duecento anni la verifica è il fattore decisivo del progresso, "
                "nella scienza, nel diritto, nella finanza e oggi nell'intelligenza artificiale.",
        "body": f'In Gravit Open Network ogni evento porta una marca temporale. Il modulo <a href="{HISTORY_KEEPER}">History Keeper</a> '
                "conserva ogni evento in un registro che può essere solo integrato e che nessuno può riscrivere. "
                f'Gli eventi sono classificati secondo i loro parametri (<a href="{GROVER}">similarità di Gower</a>), le ipotesi '
                f'coerenti vengono amplificate (sul modello dell\'<a href="{GROVER}">algoritmo di Grover</a>) e, attraverso la '
                "convergenza di prove indipendenti, ciò che resiste alla verifica viene stabilito come verità. Come ha mostrato Gödel, "
                "nessun sistema formale sufficientemente potente può dimostrare tutte le verità che può esprimere: per questo la verità "
                "non viene mai semplicemente dichiarata, ma mantenuta costantemente dalla verifica.",
        "truth": "Ognuno ha la propria versione dei fatti. La verità è una sola.",
        "quote": "Un simbolo si lucida facilmente fino a farlo brillare. La storia non si può cancellare.",
        "method": "Lavoriamo come dichiariamo. Nella nostra ricerca, in ambienti di laboratorio, alla ricerca di teorie solide e di convergenze tra fattori diversi, applichiamo esattamente i metodi che proponiamo, e nessun altro: ogni risultato porta la sua marca temporale e la sua storia, e ogni affermazione deve essere riproducibile dal codice. Così verifichiamo su noi stessi ciò che proponiamo all'umanità.",
        "verify": 'Chiunque deve poter verificare in qualsiasi momento, da sé, ciò che abbiamo dimostrato, motivato e pubblicato, senza chiederlo a noi e senza doverci dare fiducia.',
        "amodei": 'La stessa idea, la verifica indipendente da parte di terzi, è formulata da Dario Amodei, CEO di Anthropic, in <a href="https://darioamodei.com/post/we-must-pace-the-frontier"><em>We Must Pace the Frontier</em></a> (settembre 2026): «it seems vital to have a neutral third party who can actually see the details», «the public deserves to know what is going on.»',
        "purpose": "Il nostro scopo, insieme ai nostri compagni di strada, è creare un valore duraturo per le generazioni future. "
                   "Poiché lo dichiariamo, siamo tenuti a realizzarlo.",
    },
    "en": {
        "title": "Verification",
        "lead": "For more than two hundred years, verification has been the decisive factor of progress, "
                "in science, law, finance and now in artificial intelligence.",
        "body": f'In Gravit Open Network every event carries a timestamp. The <a href="{HISTORY_KEEPER}">History Keeper</a> '
                "preserves every event in an append-only record that no one can rewrite. "
                f'Events are classified by their parameters (<a href="{GROVER}">Gower similarity</a>), consistent hypotheses are '
                f'amplified (inspired by <a href="{GROVER}">Grover\'s algorithm</a>), and through the convergence of independent '
                "evidence what withstands verification is established as truth. As Gödel showed, no sufficiently powerful formal "
                "system can prove every truth it can express, which is why truth is never simply declared, but continuously "
                "maintained by verification.",
        "truth": "Everyone has their own version of the facts. The truth is one.",
        "quote": "A symbol can easily be polished to a shine. History cannot be erased.",
        "method": 'We work the way we declare. In our own research, in laboratory sandboxes, in the search for sound theories and for convergence between different factors, we use exactly the methods we propose, and no others: every result carries its timestamp and its history, and every claim must be reproducible by code. In this way we test on ourselves what we offer to humanity.',
        "verify": 'Anyone, at any time, must be able to verify independently what we have proven, justified and published, without asking us and without having to trust us.',
        "amodei": 'The same idea, independent verification by a third party, is set out by Dario Amodei, CEO of Anthropic, in <a href="https://darioamodei.com/post/we-must-pace-the-frontier"><em>We Must Pace the Frontier</em></a> (September 2026): “it seems vital to have a neutral third party who can actually see the details”, “the public deserves to know what is going on.”',
        "purpose": "Our purpose, together with our fellow founders, is to create lasting value for future generations. "
                   "Because we declare it, we are bound to deliver it.",
    },
}

# Newest first, whatever the order of entry.
NEWS = sorted(NEW + NEWS, key=lambda e: e[0], reverse=True)

# ── blog: full texts of what we publish; short items stay in NEWS ─────────
from content.blog import POSTS  # noqa: E402
from html import escape as html_escape  # noqa: E402

LABELS["blog"] = {"de": "Blog", "fr": "Blog", "it": "Blog", "en": "Blog"}
NAV.insert(NAV.index("news") + 1, "blog")
BLOG_LANG_NOTE = {"de": "Dieser Beitrag ist auf Englisch.", "fr": "Cet article est en anglais.",
                  "it": "Questo articolo è in inglese.", "en": ""}
BLOG_INTRO = {
    "de": "Hier veröffentlichen wir den vollen Text von allem, was wir auf Substack, LinkedIn und X schreiben: Gespräche mit unseren Leserinnen und Lesern, Berichte und Zusammenfassungen. Kurze Meldungen stehen unter Aktuelles.",
    "fr": "Nous publions ici le texte complet de tout ce que nous écrivons sur Substack, LinkedIn et X : dialogue avec nos lecteurs, rapports et synthèses. Les brèves sont sous Actualités.",
    "it": "Qui pubblichiamo il testo completo di tutto ciò che scriviamo su Substack, LinkedIn e X: dialogo con chi ci legge, rapporti e sintesi. Le notizie brevi sono in Attualità.",
    "en": "Here we publish the full text of everything we write on Substack, LinkedIn and X: a conversation with our readers, reports and summaries. Short items are under News.",
}
PAGES["blog"] = {
    "title": LABELS["blog"],
    "tagline": {"de": "Berichte und Gespräche", "fr": "Rapports et dialogue", "it": "Rapporti e dialogo", "en": "Reports and conversation"},
    "body": {l: f"<p>{BLOG_INTRO[l]}</p>\n<ul class=\"entries\">" + "".join(
        f'<li><div class="date">{p["date"]}</div><div class="title"><a href="/{l}/blog/{p["slug"]}/">{html_escape(p["title"])}</a></div><div>{html_escape(p["summary"])}</div></li>'
        for p in POSTS) + "</ul>" for l in LANGS},
}
for _p in POSTS:
    PAGES[f"blog/{_p['slug']}"] = {
        "title": {l: _p["title"] for l in LANGS},
        "tagline": {l: _p["date"] for l in LANGS},
        "body": {l: (f'<p class="note">{BLOG_LANG_NOTE[l]}</p>\n' if BLOG_LANG_NOTE[l] else "") + _p["html"]
                 + f'\n<p class="note"><a href="/{l}/blog/">{LABELS["blog"][l]}</a></p>' for l in LANGS},
    }

# ── 27 Nov 2026: technical news moved to gravitopennetwork.org/news/ ──────
# Only Foundation news stay here (education, consortium, reports, the Foundation itself).
FOUNDATION_NEWS_DATES = {"2026-11-09"}
NEWS = [e for e in NEWS if e[0] in FOUNDATION_NEWS_DATES]
NEWS.insert(0, ("2026-11-27",
    {"de": "Zwei Websites: Foundation und Netzwerk", "fr": "Deux sites : la Fondation et le réseau",
     "it": "Due siti: la Fondazione e la rete", "en": "Two websites: the Foundation and the network"},
    {"de": "Die Website der Foundation ist jetzt gon.foundation. Das technische Netzwerk mit Mainnet, Dokumentation, SDKs, technischem Blog und technischen Meldungen ist auf gravitopennetwork.org. Alte Adressen leiten weiter.",
     "fr": "Le site de la Fondation est désormais gon.foundation. Le réseau technique, avec mainnet, documentation, SDK, blog technique et actualités techniques, est sur gravitopennetwork.org. Les anciennes adresses redirigent.",
     "it": "Il sito della Fondazione è ora gon.foundation. La rete tecnica, con mainnet, documentazione, SDK, blog tecnico e notizie tecniche, è su gravitopennetwork.org. I vecchi indirizzi reindirizzano.",
     "en": "The Foundation's website is now gon.foundation. The technical network, with mainnet, documentation, SDKs, a technical blog and technical news, is on gravitopennetwork.org. Old addresses redirect."},
    '<a href="https://gravitopennetwork.org/">gravitopennetwork.org</a> · <a href="https://gravitopennetwork.org/news/">Technical news</a>'))
# ── 13 Dec 2026: mainnet date and public pilot (Alex: «да») ──
NEWS.insert(0, ("2026-12-13",
    {"de": "Mainnet am 15. Dezember, öffentlicher Pilot ab heute", "fr": "Mainnet le 15 décembre, pilote public dès aujourd'hui",
     "it": "Mainnet il 15 dicembre, pilota pubblico da oggi", "en": "Mainnet on 15 December, public pilot open now"},
    {"de": "Das Verfahren für die Root-Schlüssel hat am 12. Dezember begonnen. Ab heute kann jeder jedes veröffentlichte Ergebnis des Gravit Verifiers mit einem Befehl reproduzieren, mit Testschlüsseln. Die Zeremonie mit fünf Schlüsselhaltern, 3 von 5 erforderlich, folgt am 15. Dezember; das Mainnet startet, wenn sie abgeschlossen ist.",
     "fr": "La procédure des clés racines a commencé le 12 décembre. Dès aujourd'hui, chacun peut reproduire chaque résultat publié du Gravit Verifier en une commande, sur clés de test. La cérémonie avec cinq détenteurs de clés, 3 sur 5 requis, suit le 15 décembre ; le mainnet démarre lorsqu'elle est terminée.",
     "it": "La procedura delle chiavi radice è iniziata il 12 dicembre. Da oggi chiunque può riprodurre ogni risultato pubblicato del Gravit Verifier con un solo comando, su chiavi di test. La cerimonia con cinque custodi delle chiavi, 3 su 5 necessari, segue il 15 dicembre; la mainnet parte quando è completata.",
     "en": "The root key procedure started on 12 December. Since today, anyone can reproduce every published result of the Gravit Verifier in one command, on test keys. The ceremony with five key holders, 3 of 5 required, follows on 15 December; mainnet starts when it is complete."},
    '<a href="https://github.com/gon-foundation/gravit-eval-pack/releases/tag/pilot-2026-12-13">Pilot (test keys)</a> · <a href="https://gravitopennetwork.org/mainnet/">Mainnet</a>'))
TECH_NEWS_NOTE = {"de": "Technische Meldungen (Releases, Standards, Prüfläufe):", "fr": "Actualités techniques (versions, standards, essais) :",
                  "it": "Notizie tecniche (release, standard, esecuzioni):", "en": "Technical news (releases, standards, runs):"}
PAGES["news"]["body"] = {l: "{news}" + f'\n<p class="note">{TECH_NEWS_NOTE[l]} <a href="https://gravitopennetwork.org/news/">gravitopennetwork.org/news</a></p>' for l in LANGS}

# ── Home = the Gravit triad (Alex, 27 Nov 2026); intro and principle move to the Foundation page ──
TRIAD = [
    ("open-network", "Gravit Open Network", "Where perception flows", True, "https://gravitopennetwork.org/network/"),
    ("continuum", "Gravit Continuum", "Where consensus emerges", False, "https://gravitopennetwork.org/continuum/"),
    ("quantum", "Gravit Quantum", "Where time confirms truth", False, "https://gravitopennetwork.org/quantum/"),
]
# ── Two short explanations under the Verification paragraph (Alex, 2 Dec 2026: documentation, not only a GitHub link) ──
DOC_TILES = {
    "de": [("History Keeper",
            "Ein Journal von Aussagen, das nur ergänzt wird. Jede Prüfung, jeder Widerspruch und jede Korrektur kommt als neuer Eintrag hinzu; "
            "die Einträge sind in einem Merkle-Baum verkettet (wie bei Certificate Transparency, RFC 9162), sodass jede nachträgliche Änderung auffällt. "
            "Eine Zeit gilt erst als Tatsache, wenn mindestens zwei unabhängige Zeitstempeldienste sie bestätigen.", HISTORY_KEEPER),
           ("Gravit Grover",
            "Eine klassische Suche nach der Hypothese, die am besten zu unabhängigen Belegen passt. Die Gower-Ähnlichkeit vergleicht Hypothesen über "
            "Parameter verschiedener Art (Zahlen, Kategorien, ja/nein) auf einer Skala von 0 bis 1; Hypothesen, die zum Gesamtbild passen, werden "
            "wiederholt verstärkt, nach der Idee der Quantensuche von Grover. Sie läuft auf gewöhnlichen Computern und beansprucht keinen Quantenvorteil.", GROVER)],
    "fr": [("History Keeper",
            "Un journal d’affirmations auquel on ne fait qu’ajouter. Chaque vérification, contradiction ou correction devient une nouvelle entrée ; "
            "les entrées sont chaînées dans un arbre de Merkle (comme Certificate Transparency, RFC 9162), de sorte que toute modification ultérieure est détectée. "
            "Une date ne compte comme un fait que si au moins deux services d’horodatage indépendants la confirment.", HISTORY_KEEPER),
           ("Gravit Grover",
            "Une recherche classique de l’hypothèse qui s’accorde le mieux avec des preuves indépendantes. La similarité de Gower compare les hypothèses "
            "sur des paramètres de nature différente (nombres, catégories, oui/non) sur une échelle de 0 à 1 ; les hypothèses cohérentes avec l’ensemble "
            "sont amplifiées à chaque tour, selon l’idée de la recherche quantique de Grover. Elle fonctionne sur des ordinateurs ordinaires et ne revendique aucun avantage quantique.", GROVER)],
    "it": [("History Keeper",
            "Un registro di affermazioni a cui si può solo aggiungere. Ogni verifica, contraddizione o correzione diventa una nuova voce; "
            "le voci sono concatenate in un albero di Merkle (come in Certificate Transparency, RFC 9162), così ogni modifica successiva viene scoperta. "
            "Un orario vale come fatto solo se almeno due servizi di marcatura temporale indipendenti lo confermano.", HISTORY_KEEPER),
           ("Gravit Grover",
            "Una ricerca classica dell’ipotesi che meglio concorda con prove indipendenti. La similarità di Gower confronta le ipotesi su parametri "
            "di tipo diverso (numeri, categorie, sì/no) su una scala da 0 a 1; le ipotesi coerenti con il quadro d’insieme vengono amplificate a ogni passo, "
            "secondo l’idea della ricerca quantistica di Grover. Funziona su computer ordinari e non rivendica alcun vantaggio quantistico.", GROVER)],
    "en": [("History Keeper",
            "An append-only journal of claims. Every check, contradiction and correction is added as a new entry; the entries are chained in a "
            "Merkle tree (as in Certificate Transparency, RFC 9162), so any later change to a past entry is detected. "
            "A time counts as a fact only when at least two independent time-stamping authorities confirm it.", HISTORY_KEEPER),
           ("Gravit Grover",
            "A classical search for the hypothesis that best fits independent evidence. Gower similarity compares hypotheses across parameters "
            "of different kinds (numbers, categories, yes/no) on one scale from 0 to 1; hypotheses consistent with the whole picture are amplified "
            "round after round, following the idea of Grover's quantum search. It runs on ordinary computers and claims no quantum speed-up.", GROVER)],
}
DOC_MORE = {"de": "Code und Dokumentation auf GitHub", "fr": "Code et documentation sur GitHub",
            "it": "Codice e documentazione su GitHub", "en": "Code and documentation on GitHub"}
def doc_tiles(l):
    return '<div class="doc-tiles">' + "".join(
        f'<div class="doc-tile" tabindex="0"><div class="doc-tile-name">{t}</div><p>{d}</p>'
        f'<a href="{u}">{DOC_MORE[l]} →</a></div>' for t, d, u in DOC_TILES[l]) + "</div>\n"
_principle = {l: (f'<p>{HOME["intro"][l]}</p>\n<section class="principle"><h2>{PRINCIPLE[l]["title"]}</h2>'
                  f'<p class="principle-lead">{PRINCIPLE[l]["lead"]}</p><p>{PRINCIPLE[l]["body"]}</p>{doc_tiles(l)}'
                  f'<p class="principle-truth">{PRINCIPLE[l]["truth"]}</p><blockquote>{PRINCIPLE[l]["quote"]}</blockquote>'
                  f'<p>{PRINCIPLE[l]["method"]}</p><p class="principle-truth">{PRINCIPLE[l]["verify"]}</p>'
                  f'<p class="note">{PRINCIPLE[l]["amodei"]}</p><p>{PRINCIPLE[l]["purpose"]}</p></section>\n')
              for l in LANGS}
# ── The network in brief (moved from gravitopennetwork.org/foundation/ on 2 Dec 2026; that page now redirects here) ──
NETWORK_TEXT = {
    "en": ("About the network",
           "Gravit Open Network is a distributed infrastructure for epistemic execution and verifiable knowledge. "
           "It introduces Epistemic Execution Systems (EES) as a standard that preserves origin, reasoning, and conditions "
           "of every AI-generated output as an immutable structure, forming the Gravit Triad infrastructure built upon it.",
           "Verification is a system primitive, and truth is treated as a continuously maintained state rather than a declared "
           "outcome. Independent validators operate as epistemic agents within a multi-agent verification system that transforms "
           "probabilistic outputs into stable epistemic states.",
           "Mainnet: 15 December 2026 (procedure started on 12 December), see"),
    "de": ("Über das Netzwerk",
           "Gravit Open Network ist eine verteilte Infrastruktur für epistemische Ausführung und überprüfbares Wissen. "
           "Es führt Epistemic Execution Systems (EES) als Standard ein, der Ursprung, Begründung und Bedingungen jedes "
           "KI-erzeugten Ergebnisses als unveränderliche Struktur bewahrt und die darauf aufbauende Infrastruktur der Gravit-Triade bildet.",
           "Verifikation ist ein Grundbaustein des Systems, und Wahrheit gilt als fortlaufend gepflegter Zustand statt als erklärtes "
           "Ergebnis. Unabhängige Validatoren wirken als epistemische Agenten in einem Multi-Agenten-Verifikationssystem, das "
           "wahrscheinlichkeitsbasierte Ergebnisse in stabile epistemische Zustände überführt.",
           "Mainnet: 15. Dezember 2026 (Verfahren begonnen am 12. Dezember), siehe"),
    "fr": ("À propos du réseau",
           "Gravit Open Network est une infrastructure distribuée pour l’exécution épistémique et la connaissance vérifiable. "
           "Il introduit les Epistemic Execution Systems (EES), un standard qui préserve l’origine, le raisonnement et les conditions "
           "de chaque résultat produit par l’IA sous une forme immuable, et qui fonde l’infrastructure de la triade Gravit.",
           "La vérification est une brique de base du système, et la vérité est traitée comme un état entretenu en permanence plutôt "
           "que comme un résultat proclamé. Des validateurs indépendants agissent comme agents épistémiques dans un système de "
           "vérification multi-agents qui transforme des résultats probabilistes en états épistémiques stables.",
           "Mainnet : 15 décembre 2026 (procédure lancée le 12 décembre), voir"),
    "it": ("Sulla rete",
           "Gravit Open Network è un’infrastruttura distribuita per l’esecuzione epistemica e la conoscenza verificabile. "
           "Introduce gli Epistemic Execution Systems (EES), uno standard che conserva origine, ragionamento e condizioni di ogni "
           "risultato prodotto dall’IA come struttura immutabile, e su cui si fonda l’infrastruttura della triade Gravit.",
           "La verifica è un elemento fondamentale del sistema, e la verità è trattata come uno stato mantenuto continuamente invece "
           "che come un risultato dichiarato. Validatori indipendenti operano come agenti epistemici in un sistema di verifica "
           "multi-agente che trasforma risultati probabilistici in stati epistemici stabili.",
           "Mainnet: 15 dicembre 2026 (procedura avviata il 12 dicembre), vedi"),
}
_network = {l: (f'<h2>{NETWORK_TEXT[l][0]}</h2>\n<p>{NETWORK_TEXT[l][1]}</p>\n<p>{NETWORK_TEXT[l][2]}</p>\n'
                f'<p>{NETWORK_TEXT[l][3]} <a href="https://gravitopennetwork.org/mainnet/">gravitopennetwork.org/mainnet</a>.</p>\n')
            for l in LANGS}
_FOUNDATION_LEGAL = dict(PAGES["foundation"]["body"])  # about, purpose, principles; used by foundation_sections()
PAGES["foundation"]["body"] = {l: _principle[l] + _network[l] + PAGES["foundation"]["body"][l] for l in LANGS}
# ── Foundation news: OVAIC and Agora (added 27 Nov 2026, facts from ovaic.org and agoranet.work) ──
NEWS += [
    ("2026-10-19",
     {"de": "OVAIC in Zürich gegründet", "fr": "Fondation d'OVAIC à Zurich", "it": "OVAIC fondato a Zurigo", "en": "OVAIC founded in Zurich"},
     {"de": "Das Open Verifiable AI Consortium wurde in Zürich gegründet: Gründungsversammlung am 18. Oktober 2026 online, schriftliche Annahme der Statuten am 19. Oktober 2026, einstimmig. Gründungsmitglieder: ImpulseOne GmbH (Schaffhausen), TON Provider (Zürich) und die Gravit Open Network Foundation als Initiantin. Die Foundation ist Mitglied zu denselben Bedingungen wie alle anderen und hat keine Sonderrechte. OVAIC ist ein unabhängiger Verein nach Schweizer Recht; die Eintragung ins Handelsregister folgt in Kürze. OVAIC ist offen für neue Mitglieder.",
      "fr": "L'Open Verifiable AI Consortium a été fondé à Zurich : assemblée constitutive le 18 octobre 2026 en ligne, adoption écrite des statuts le 19 octobre 2026, à l'unanimité. Membres fondateurs : ImpulseOne GmbH (Schaffhouse), TON Provider (Zurich) et la Gravit Open Network Foundation, à l'initiative. La Fondation est membre aux mêmes conditions que tous les autres et ne détient aucun droit particulier. OVAIC est une association indépendante de droit suisse ; l'inscription au registre du commerce suivra prochainement. OVAIC est ouverte à de nouveaux membres.",
      "it": "L'Open Verifiable AI Consortium è stato fondato a Zurigo: assemblea costitutiva il 18 ottobre 2026 online, adozione scritta dello statuto il 19 ottobre 2026, all'unanimità. Membri fondatori: ImpulseOne GmbH (Sciaffusa), TON Provider (Zurigo) e la Gravit Open Network Foundation come promotrice. La Fondazione è membro alle stesse condizioni di tutti gli altri e non ha diritti speciali. OVAIC è un'associazione indipendente di diritto svizzero; l'iscrizione nel registro di commercio seguirà a breve. OVAIC è aperta a nuovi membri.",
      "en": "The Open Verifiable AI Consortium was founded in Zurich: founding meeting on 18 October 2026, online; written adoption of the statutes on 19 October 2026, unanimous. Founding members: ImpulseOne GmbH (Schaffhausen), TON Provider (Zurich) and the Gravit Open Network Foundation as initiator. The Foundation is one member on the same terms as all others and holds no special rights. OVAIC is an independent association under Swiss law (Verein); entry in the commercial register follows soon. OVAIC is open to new members."},
     '<a href="https://ovaic.org/">ovaic.org</a>'),
    ("2026-10-13",
     {"de": "Agora: ein öffentlicher Platz zum Nachprüfen von Behauptungen", "fr": "Agora : une place publique pour vérifier les affirmations",
      "it": "Agora: una piazza pubblica per verificare le affermazioni", "en": "Agora: a public square for checking claims"},
     {"de": "Auf agoranet.work beginnt Agora neu: Wer eine Behauptung aufstellt, veröffentlicht sie mit ihren Daten und einem Befehl zum Nachrechnen. Unabhängige Prüfer wiederholen die Rechnung und unterschreiben einen Beleg: nachvollzogen, nicht nachvollzogen oder zu wenig Daten. Der Status folgt allein aus den Belegen. Am 21. Oktober erschien der erste Beleg eines unabhängigen Prüfers. Agora ist eine unabhängige Plattform, kein Gravit-Produkt; die ersten Behauptungen stammen aus unserem Team, ein Rat mit Mitgliedern ausserhalb davon ist noch zu bilden.",
      "fr": "Sur agoranet.work, Agora repart : qui avance une affirmation la publie avec ses données et une commande pour la recalculer. Des vérificateurs indépendants refont le calcul et signent un reçu : reproduit, non reproduit ou données insuffisantes. Le statut découle uniquement des reçus. Le 21 octobre, le premier reçu d'un vérificateur indépendant a été publié. Agora est une plateforme indépendante, pas un produit Gravit ; les premières affirmations viennent de notre équipe, un conseil comptant des membres extérieurs reste à former.",
      "it": "Su agoranet.work Agora riparte: chi avanza un'affermazione la pubblica con i suoi dati e un comando per ricalcolarla. Verificatori indipendenti ripetono il calcolo e firmano una ricevuta: riprodotto, non riprodotto o dati insufficienti. Lo stato deriva solo dalle ricevute. Il 21 ottobre è stata pubblicata la prima ricevuta di un verificatore indipendente. Agora è una piattaforma indipendente, non un prodotto Gravit; le prime affermazioni vengono dal nostro team, un consiglio con membri esterni è ancora da costituire.",
      "en": "On agoranet.work, Agora starts anew: whoever makes a claim publishes it with its data and one command to recompute it. Independent checkers repeat the computation and sign a receipt: reproduced, not reproduced or insufficient data. The status follows from the receipts alone. On 21 October the first receipt from an independent checker was published. Agora is an independent platform, not a Gravit product; the first claims come from our team, and a council with members outside it is still to be formed."},
     '<a href="https://agoranet.work/">agoranet.work</a>'),
]
NEWS.sort(key=lambda e: e[0], reverse=True)

# ── 22 languages (Alex, 2 Dec 2026) ───────────────────────────────────────
# German, French and Italian are the legal languages: the full site, with every document Swiss law requires.
# All other languages, English included, carry general information about the Foundation only;
# their footer links to the legal pages in German and names the legally binding versions.
from .info_a import T as _TA  # noqa: E402
from .info_b import T as _TB  # noqa: E402
from .info_c import T as _TC  # noqa: E402

INFO = {**_TA, **_TB, **_TC}
LEGAL_LANGS = ["de", "fr", "it"]
INFO_LANGS = ["en", "es", "pt", "pl", "cs", "sk", "sl", "sr", "hu", "lt", "lv", "et", "sv", "no", "uk", "be", "ru", "ja", "ko"]
ALL_LANGS = LEGAL_LANGS + INFO_LANGS
INFO_PAGES = ["foundation", "people", "contact"]
INFO_FOOTER = ["impressum", "privacy", "statutes"]
AMODEI = "https://darioamodei.com/post/we-must-pace-the-frontier"
AMODEI_QUOTE = ("“it seems vital to have a neutral third party who can actually see the details”, "
                "“the public deserves to know what is going on.”")
for _l in INFO_LANGS:
    _t = INFO[_l]
    LANG_NAMES[_l] = _t["name"]
    for _s in INFO_PAGES + INFO_FOOTER:
        LABELS[_s][_l] = _t[_s]
    COMMON["legal_form"][_l] = _t["legal_form"]
    COMMON["copyright"][_l] = COMMON["copyright"]["de"]
    COMMON["from"][_l] = _t["from_"]
    COMMON["to_world"][_l] = _t["to_world"]
    COMMON["address"][_l] = _t["address"]
    COMMON["board"][_l] = _t["board"]
    HOME["intro"][_l] = _t["intro"]
    for _slug, _name, _roles in BOARD:
        _roles[_l] = _t["role_pres"] if _slug == "konviser" else _t["role_vp"]


def info_foundation(l):
    t = INFO[l]
    f = lambda s: s.replace("{HK}", HISTORY_KEEPER).replace("{GR}", GROVER).replace("{AM}", AMODEI)  # noqa: E731
    tiles = '<div class="doc-tiles">' + "".join(
        f'<div class="doc-tile" tabindex="0"><div class="doc-tile-name">{name}</div><p>{text}</p>'
        f'<a href="{url}">{t["doc_more"]} →</a></div>'
        for name, text, url in (("History Keeper", t["hk_text"], HISTORY_KEEPER), ("Gravit Grover", t["gr_text"], GROVER))) + "</div>\n"
    principles = "".join(f"  <li><strong>{a}:</strong> {b}</li>\n" for a, b in t["principles"])
    return (f'<p>{t["intro"]}</p>\n<section class="principle"><h2>{t["p_title"]}</h2>'
            f'<p class="principle-lead">{t["p_lead"]}</p><p>{f(t["p_body"])}</p>{tiles}'
            f'<p class="principle-truth">{t["p_truth"]}</p><blockquote>{t["p_quote"]}</blockquote>'
            f'<p>{t["p_method"]}</p><p class="principle-truth">{t["p_verify"]}</p>'
            f'<p class="note">{f(t["p_amodei"])} {AMODEI_QUOTE}</p><p>{t["p_purpose"]}</p></section>\n'
            f'<h2>{t["net_title"]}</h2>\n<p>{t["net_p1"]}</p>\n<p>{t["net_p2"]}</p>\n'
            f'<p>{t["net_mainnet"]} <a href="https://gravitopennetwork.org/mainnet/">gravitopennetwork.org/mainnet</a>.</p>\n'
            f'<h2>{t["about_title"]}</h2>\n<p>{t["about_text"]}</p>\n<dl class="facts">\n'
            f'  <dt>{t["f_form"]}</dt><dd>{t["f_form_v"]}</dd>\n  <dt>{t["f_seat"]}</dt><dd>{t["f_seat_v"]}</dd>\n'
            f'  <dt>{t["f_founded"]}</dt><dd>{t["f_founded_v"]}</dd>\n'
            f'  <dt>{t["f_address"]}</dt><dd>Dufourstrasse 56, 8008 Zürich</dd>\n</dl>\n'
            f'<h2>{t["purpose_title"]}</h2>\n<p>{t["purpose_text"]}</p>\n'
            f'<h2>{t["principles_title"]}</h2>\n<ul>\n{principles}</ul>')


for _l in INFO_LANGS:
    PAGES["foundation"]["body"][_l] = info_foundation(_l)
    PAGES["people"]["tagline"][_l] = INFO[_l]["board"]
    PAGES["people"]["body"][_l] = "{board}"
    PAGES["contact"]["tagline"][_l] = "Gravit Open Network Foundation"
    PAGES["contact"]["body"][_l] = f'<p>{COMMON["address"][_l]}</p>\n<p><a href="/contact/">{INFO[_l]["contact_form"]}</a></p>'
for _s in PAGES:
    PAGES[_s]["langs"] = ALL_LANGS if _s in INFO_PAGES else LEGAL_LANGS


# ── Foundation page in six sections with a menu at the top (2 Dec 2026, Alex) ──
SECTIONS = ("about", "principles", "news", "purpose", "network", "philosophy")
SECTION_LABELS = {
    "en": ("About", "Principles", "News", "Purpose", "Gravit Open Network", "Philosophy"),
    "de": ("Über uns", "Prinzipien", "Aktuelles", "Zweck", "Gravit Open Network", "Philosophie"),
    "fr": ("À propos", "Principes", "Actualités", "But", "Gravit Open Network", "Philosophie"),
    "it": ("Chi siamo", "Principi", "Notizie", "Scopo", "Gravit Open Network", "Filosofia"),
    "es": ("Quiénes somos", "Principios", "Novedades", "Finalidad", "Gravit Open Network", "Filosofía"),
    "pt": ("Quem somos", "Princípios", "Novidades", "Finalidade", "Gravit Open Network", "Filosofia"),
    "pl": ("O nas", "Zasady", "Aktualności", "Cel", "Gravit Open Network", "Filozofia"),
    "cs": ("O nás", "Zásady", "Aktuality", "Účel", "Gravit Open Network", "Filozofie"),
    "sk": ("O nás", "Zásady", "Aktuality", "Účel", "Gravit Open Network", "Filozofia"),
    "sl": ("O nas", "Načela", "Novice", "Namen", "Gravit Open Network", "Filozofija"),
    "sr": ("О нама", "Начела", "Новости", "Сврха", "Gravit Open Network", "Филозофија"),
    "hu": ("Rólunk", "Alapelvek", "Hírek", "Cél", "Gravit Open Network", "Filozófia"),
    "lt": ("Apie mus", "Principai", "Naujienos", "Tikslas", "Gravit Open Network", "Filosofija"),
    "lv": ("Par mums", "Principi", "Jaunumi", "Mērķis", "Gravit Open Network", "Filozofija"),
    "et": ("Meist", "Põhimõtted", "Uudised", "Eesmärk", "Gravit Open Network", "Filosoofia"),
    "sv": ("Om oss", "Principer", "Aktuellt", "Syfte", "Gravit Open Network", "Filosofi"),
    "no": ("Om oss", "Prinsipper", "Aktuelt", "Formål", "Gravit Open Network", "Filosofi"),
    "uk": ("Про нас", "Принципи", "Новини", "Мета", "Gravit Open Network", "Філософія"),
    "be": ("Пра нас", "Прынцыпы", "Навіны", "Мэта", "Gravit Open Network", "Філасофія"),
    "ru": ("О нас", "Принципы", "Новости", "Цель", "Gravit Open Network", "Философия"),
    "ja": ("私たちについて", "原則", "お知らせ", "目的", "Gravit Open Network", "哲学"),
    "ko": ("소개", "원칙", "소식", "목적", "Gravit Open Network", "철학"),
}
ALL_NEWS = {"de": "Alle Meldungen", "fr": "Toutes les actualités", "it": "Tutte le notizie", "en": "All news"}
MAINNET_LINK = '<a href="https://gravitopennetwork.org/mainnet/">gravitopennetwork.org/mainnet</a>'


def foundation_sections(l):
    """Body of the Foundation page: a section menu, then About, Principles, News, Purpose, Gravit Open Network, Philosophy."""
    if l in LANGS:
        pr, net = PRINCIPLE[l], NETWORK_TEXT[l]
        about_h, purpose_h, principles_h = [c.split("</h2>", 1)[1].strip() for c in _FOUNDATION_LEGAL[l].split("<h2>")[1:4]]
        intro, tiles = HOME["intro"][l], doc_tiles(l)
        v_title, v_lead, v_body = pr["title"], pr["lead"], pr["body"]
        phil = (pr["truth"], pr["quote"], pr["method"], pr["verify"], pr["amodei"], pr["purpose"])
        net_title, net_p1, net_p2, mainnet = net
        # 5 Dec 2026 (Alex): only Foundation news here; the mainnet line is technical news (gravitopennetwork.org)
        news = ('{latest}\n'
                f'<p><a href="/{"de" if l == "en" else l}/news/">{ALL_NEWS[l]} →</a></p>')
    else:
        t = INFO[l]
        f = lambda x: x.replace("{HK}", HISTORY_KEEPER).replace("{GR}", GROVER).replace("{AM}", AMODEI)  # noqa: E731
        intro = t["intro"]
        tiles = '<div class="doc-tiles">' + "".join(
            f'<div class="doc-tile" tabindex="0"><div class="doc-tile-name">{n}</div><p>{x}</p><a href="{u}">{t["doc_more"]} →</a></div>'
            for n, x, u in (("History Keeper", t["hk_text"], HISTORY_KEEPER), ("Gravit Grover", t["gr_text"], GROVER))) + "</div>\n"
        v_title, v_lead, v_body = t["p_title"], t["p_lead"], f(t["p_body"])
        phil = (t["p_truth"], t["p_quote"], t["p_method"], t["p_verify"], f(t["p_amodei"]) + " " + AMODEI_QUOTE, t["p_purpose"])
        net_title, net_p1, net_p2 = t["net_title"], t["net_p1"], t["net_p2"]
        from . import foundation_news_i18n as _FN  # 5 Dec 2026 (Alex): Foundation news, translated
        _dated = {e[0]: e for e in NEWS}
        _order = ["2026-11-27", "2026-11-09", "2026-10-19", "2026-10-13"]
        news = '<ul class="entries">' + "".join(
            f'<li><div class="date">{d}</div><div class="title">{ti}</div><div>{tx}</div>'
            + (f'<div class="links">{_dated[d][3]}</div>' if d in _dated and len(_dated[d]) > 3 else "") + "</li>"
            for d, (ti, tx) in zip(_order, _FN.T[l])) + "</ul>"
        about_h = (f'<p>{t["about_text"]}</p>\n<dl class="facts">\n'
                   f'  <dt>{t["f_form"]}</dt><dd>{t["f_form_v"]}</dd>\n  <dt>{t["f_seat"]}</dt><dd>{t["f_seat_v"]}</dd>\n'
                   f'  <dt>{t["f_founded"]}</dt><dd>{t["f_founded_v"]}</dd>\n'
                   f'  <dt>{t["f_address"]}</dt><dd>Dufourstrasse 56, 8008 Zürich</dd>\n</dl>')
        purpose_h = f'<p>{t["purpose_text"]}</p>'
        principles_h = "<ul>\n" + "".join(f"  <li><strong>{a}:</strong> {b}</li>\n" for a, b in t["principles"]) + "</ul>"
    labels = dict(zip(SECTIONS, SECTION_LABELS[l]))
    truth, quote, method, verify, amodei, purpose = phil
    parts = {
        "about": f"<p>{intro}</p>\n{about_h}",
        "principles": principles_h,
        "news": news,
        "purpose": purpose_h,
        "network": (f'<h3>{v_title}</h3>\n<p class="principle-lead">{v_lead}</p>\n<p>{v_body}</p>\n{tiles}'
                    f'<h3>{net_title}</h3>\n<p>{net_p1}</p>\n<p>{net_p2}</p>'),
        "philosophy": (f'<p class="principle-truth">{truth}</p>\n<blockquote>{quote}</blockquote>\n<p>{method}</p>\n'
                       f'<p class="principle-truth">{verify}</p>\n<p class="note">{amodei}</p>\n<p>{purpose}</p>'),
    }
    from . import foundation_tiles as _FT  # 5 Dec 2026 (Alex): six glowing tiles; each section opens on click
    _ft = _FT.T[l]
    menu = '<div class="l1" role="navigation" aria-label="Foundation">' + "".join(
        f'<a href="#{k}"><div class="ic"></div><div class="t">{labels[k]}</div><div class="d">{_ft[i]}</div>'
        f'<div class="m">{_ft[6]} →</div></a>' for i, k in enumerate(SECTIONS)) + "</div>\n"
    return menu + "".join(
        f'<section id="{k}" class="f-section{" principle" if k == "philosophy" else ""}"><h2>{labels[k]}</h2>\n{parts[k]}\n</section>\n'
        for k in SECTIONS)


for _l in ALL_LANGS:
    PAGES["foundation"]["body"][_l] = foundation_sections(_l)
