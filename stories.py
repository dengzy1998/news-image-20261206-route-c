# stories.py — news-image-20261206 route C ("numbers-first broadsheet").
# Ledger as NAMED DICTS only (never position-sensitive lists).
# Every fact verified live by the builder 2026-12-06 ~10:30 CST; see stories.md
# for source + date per story. Build time: 6 Dec 2026 ~10:45 CST (02:45 UTC).

NUMBERS = [
    dict(value="65",
         label="YEARS SINCE THE LAST U.S. MILITARY EXECUTION",
         source="U.S. Army · 5 Dec"),
    dict(value="600,000+",
         label="RUSSIAN TROOPS KILLED IN UKRAINE, MI6 SAYS",
         source="MI6 chief, Doha · 5 Dec"),
    dict(value="103,000",
         label="TENTS FLOODED IN GAZA'S THREE STORM WAVES",
         source="Gaza Gov Media Office · 5 Dec"),
    dict(value="$1.5TN",
         label="PENTAGON BUDGET HEGSETH CALLS 'BARE MINIMUM'",
         source="Reuters · 5 Dec"),
    dict(value="23",
         label="HOURS A DAY U.S. STOCKS WILL TRADE FROM TONIGHT",
         source="Nasdaq / NYSE Arca · 6 Dec"),
]

HERO = dict(
    kicker="THE DAY'S LEAD STORY",
    headline="HASAN EXECUTED AT FORT HOOD",
    body=("The Army executed Nidal Hasan by firing squad at Fort Hood; he was "
          "pronounced dead at 1:17 pm CT. It is the first U.S. military execution "
          "since 1961 and the first by firing squad since 1945. Hasan killed 13 "
          "at the same base in 2009."),
    why="WHY IT MATTERS: Seventeen years of appeals end at the base where Hasan killed 13.",
    source="OFFICIAL — U.S. Army statement · AP / CNN · 5 Dec 2026",
    label="OFFICIAL",
)

# Big cards 1-8. Pin numbers match the numbered pins on the schematic map.
CARDS = [
    dict(num=1, region="MIDDLE EAST", label="REPORTED",
         headline="SAUDI–HOUTHI WAR FLARES",
         body=("Coalition launches a 'decisive response' after Houthi missiles "
               "reach Riyadh; one is intercepted. Houthis threaten the Faisaliah "
               "Tower and Aramco."),
         why="WHY: A shattered truce puts Riyadh and Red Sea shipping at risk.",
         source="REPORTED — Reuters · 5 Dec"),
    dict(num=2, region="EUROPE", label="REPORTED",
         headline="UKRAINE HITS MISSILE-FUEL PLANT",
         body=("Missiles and drones strike the Redkino plant in Tver overnight; "
               "monitors report at least 10 blasts. The plant makes fuel for "
               "cruise missiles."),
         why="WHY: Kyiv's deep-strike campaign now targets missile supply itself.",
         source="REPORTED — Kyiv Independent · 6 Dec"),
    dict(num=3, region="EUROPE", label="OFFICIAL",
         headline="MI6: 600,000+ RUSSIAN DEAD",
         body=("MI6 chief Blaise Metreweli says over 600,000 Russian troops have "
               "been killed in Ukraine, with 1.6 million casualties and 50,000 "
               "lost a month."),
         why="WHY: The highest Western toll yet — and a war of 'grinding attrition'.",
         source="OFFICIAL — MI6 chief, Doha Forum · 5 Dec"),
    dict(num=4, region="NORTH AMERICA", label="OFFICIAL",
         headline="CIA: IRAN 'NO OIL REVENUE'",
         body=("CIA chief John Ratcliffe says the blockade leaves Iran no oil "
               "income by year-end, the first time in 47 years. The U.S. needs "
               "no deal."),
         why="WHY: 'Strategic patience' replaces talks as the U.S. Iran policy.",
         source="OFFICIAL — CIA director, Reagan Forum · 5 Dec"),
    dict(num=5, region="EAST ASIA", label="REPORTED",
         headline="CHINA'S ORBITAL WEAPON TEST",
         body=("A U.S. admiral calls China's late-October test — a projectile "
               "fired from a satellite to intercept a missile — 'brazen'. The "
               "first of its kind."),
         why="WHY: Space warfare moves from theory to a tested weapon.",
         source="REPORTED — Reuters · 5 Dec"),
    dict(num=6, region="NORTH AMERICA", label="OFFICIAL",
         headline="STOCKS GO 23 HOURS A DAY",
         body=("Nasdaq and NYSE Arca open an overnight session tonight at 9 pm "
               "ET. U.S. stocks will trade 23 hours a day, five days a week."),
         why="WHY: The U.S. market goes near round-the-clock for the first time.",
         source="OFFICIAL — Nasdaq / NYSE Arca · 6 Dec"),
    dict(num=7, region="NORTH AMERICA", label="OFFICIAL",
         headline="HEGSETH: $1.5TN 'BARE MINIMUM'",
         body=("The Pentagon chief urges Congress to fund Trump's $1.5 trillion "
               "military budget at the Reagan Forum — up from $901 billion "
               "approved for 2026."),
         why="WHY: The biggest ask ever, tied to the Iran war and a shutdown deal.",
         source="OFFICIAL — Reuters · 5 Dec"),
    dict(num=8, region="NORTH AMERICA", label="REPORTED",
         headline="10,000 MARCH FOR SLAIN CHEF",
         body=("Thousands cross the Brooklyn Bridge for Liang Jiecai, 42, who "
               "died Dec 4 after a Nov 25 subway beating. Three teenagers are "
               "charged."),
         why="WHY: A chef's death turns subway safety into a political fight.",
         source="REPORTED — AP / USA Today · 5 Dec"),
]

# One-line briefs. label is one of REPORTED / OFFICIAL / OUTCOME PENDING.
ONELINERS = [
    dict(lead="GAZA STORM",
         text="103,000 tents flooded in 3 waves",
         source="TRT", label="REPORTED"),
    dict(lead="CHESS GAME 10",
         text="Gukesh trails 3.5–5.5; 15:00 CET",
         source="FIDE", label="OUTCOME PENDING"),
    dict(lead="ICE SHOOTING",
         text="Man shot Fri now critical but stable",
         source="AP", label="REPORTED"),
    dict(lead="FORT HOOD FILMED",
         text="Staff told to film the execution",
         source="NBC", label="REPORTED"),
    dict(lead="BITCOIN $44,000",
         text="After Friday's crash below $42,000",
         source="Reuters", label="REPORTED"),
    dict(lead="INDIA POLICE MEET",
         text="Modi closes 61st DGP conference",
         source="PIB", label="REPORTED"),
    dict(lead="NFL SUNDAY",
         text="Games kick off today; results land tonight",
         source="", label="OUTCOME PENDING"),
    dict(lead="KYIV HIT AGAIN",
         text="Russian strike damages homes on Sat",
         source="AP", label="REPORTED"),
]

# UTC timeline strip. PENDING entries have no outcome yet at build time.
TIMELINE = [
    dict(time="19:17 UTC 5 DEC", label="HASAN EXECUTED"),
    dict(time="22:03 UTC 5 DEC", label="ICE VICTIM STABLE"),
    dict(time="00:41 UTC", label="UKRAINE HITS REDKINO"),
    dict(time="01:00 UTC", label="GAZA BRACES FOR STORM"),
    dict(time="14:00 UTC", label="CHESS GAME 10 · PENDING"),
    dict(time="02:00 UTC 7 DEC", label="23-HR TRADING · PENDING"),
]

# Schematic map pins: (x, y) in image coords; number matches card num.
MAP_PINS = [
    dict(num=1, x=648, y=388, place="Riyadh"),
    dict(num=2, x=566, y=342, place="Tver"),
    dict(num=3, x=532, y=362, place="Ukraine"),
    dict(num=4, x=148, y=376, place="Simi Valley"),
    dict(num=5, x=838, y=358, place="China"),
    dict(num=6, x=272, y=346, place="New York"),
    dict(num=7, x=256, y=382, place="Washington"),
    dict(num=8, x=282, y=360, place="Brooklyn"),
]

DATE_CHECK = [
    "Fujian tunnel fire, 26 dead (4 Dec)",
    "Bolton sentenced, 6 months (4 Dec)",
    "Waltz named press secretary (4 Dec)",
    "Sarov blast, 5 killed (3 Dec)",
    "Bonta drops death-penalty defence (3 Dec)",
    "Trump 300% tariff warning (4 Dec)",
    "Taiwan premier refuses countersignature, 11th time (4 Dec)",
]

FOOTER_LINES = [
    "LABELS: OFFICIAL = government, court or exchange statement · REPORTED = reported by named outlets, not independently confirmed · CLAIM = single-source assertion, unverified · OUTCOME PENDING = scheduled event, result not yet known at build time.",
    "SOURCES: AP · Reuters · CNN · NBC · Kyiv Independent · TRT World · FIDE · Nasdaq · PIB · U.S. Army. Full ledger with dates: stories.md.",
    "Built 6 Dec 2026 ~10:45 CST from reports filed 5–6 Dec 2026. Sunday 6 December 2026.",
]

MASTHEAD_TITLE = "THE WORLD IN ONE PAGE"
MASTHEAD_DATE = "SUNDAY 6 DECEMBER 2026"
MASTHEAD_BUILT = "BUILT 6 DEC 2026 · ~10:45 CST"
NUMBERS_TITLE = "THE DAY IN NUMBERS"
NUMBERS_NOTE = "EVERY FIGURE VERIFIED — SOURCE NAMED BELOW IT"
MAP_TITLE = "THE WORLD — WHERE IT HAPPENED"
MAP_NOTE = "SCHEMATIC, NOT TO SCALE · PINS 1–8 MATCH THE CARDS BELOW"
TIMELINE_TITLE = "THE DAY IN UTC"
ONELINERS_TITLE = "ALSO TODAY"
