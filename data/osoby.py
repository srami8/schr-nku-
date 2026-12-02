# Přímí předci podle Kekulého čísel: 1 = výchozí osoba (ten, pro koho rodokmen děláme),
# otec osoby n má číslo 2n, matka 2n+1. Tedy 2 = otec, 3 = matka, 4–7 prarodiče, 8–15 pradědečci a prababičky…
#
# Každá osoba:  číslo: dict(n="Jméno Příjmení", y="1850–1910", st="doc", f=[...], r=[...], note="...")
#   n    jméno; ženy rodným příjmením („Anna Dvořáková“), u nejistého čtení otazník („Marie Špalková (?)“)
#   y    roky života pro přehledy: "* 1931" (žije / úmrtí neznámé), "1850–1910", "asi 1720–1785", "1680 – před 1740"
#   st   stav doložení:  doc  = doloženo matrikou (čteno přímo ze snímku)
#                        prob = pravděpodobné (shoda údajů, ale ne přímý doklad)
#                        fam  = údaj od rodiny / z rodinného dokumentu
#                        mh   = jen z cizího rodokmenu na internetu (MyHeritage, Geni…) – neověřeno
#                        unk  = neznámé (jen místo v rodokmenu)
#   f    fakta jako krátké věty: "* 12. 3. 1873 Hořice čp. 477", "kovář", "× 28. 1. 1897 Anna Stejskalová", "† 14. 5. 1902"
#        (* narození, × sňatek, † úmrtí – podle těchto značek web pozná sňatky a místa pro mapu)
#   r    klíče zápisů z data/zaznamy.json, které osobu dokládají
#   note poznámka: proč je údaj nejistý, rozpory, odkud se vzal
#   sex  jen u osoby 1: "M" nebo "F" (u ostatních plyne z čísla)
# Žijící lidé: jen jméno a rok narození (soukromí), note="Žijící – údaje jen základní."
# Neznámý otec nemanželského dítěte: dict(n="otec neuveden", st="unk", f=[], note="…")

P = {
    1: dict(n="Radek Schramhauser", y="* 1993", st="fam", sex="M", f=[], r=[],
            note="Žijící – údaje jen základní. Výchozí osoba."),
    2: dict(n="Jan Schramhauser", y="* 1967", st="fam", f=["* 1967 Jindřichův Hradec"], r=[],
            note="Žijící – údaje jen základní. Údaj od Radka (syn)."),
    3: dict(n="Martina Nawratová", y="* 1973", st="fam", f=["* 1973 Dačice"], r=[],
            note="Žijící – údaje jen základní. Provdaná Schramhauserová. Údaj od Radka (syn). Za svobodna Nawratová (s W, jako její otec)."),
    4: dict(n="Jan Schramhauser", y="1937–2006", st="fam", f=["* 17. 3. 1937 Skořice, okr. Rokycany", "† 2006"], r=[],
            note="Údaj od Radka (vnuk): narozen 17. 3. 1937 ve Skořicích (okres Rokycany) – datum Radek potvrdil. Dřívější domněnka „ze Starého Města pod Landštejnem“ neplatí, rodina tam přišla až po válce."),
    5: dict(n="Marie Strnadová", y="* asi 1949", st="fam", f=[], r=[],
            note="Žijící – údaje jen základní. Provdaná Schramhauserová. Údaj od Radka (vnuk)."),
    6: dict(n="Jiří Nawrat", y="1949–2020", st="fam", f=["* 1949 Karviná (?)", "† 2020"], r=[],
            note="Údaj od Radka (vnuk): „Návrat s dvojitým W“ = Nawrat (polský pravopis, běžný na Karvinsku). Pochází z Karviné (narozen tam? upřesnit)."),
    7: dict(n="Věra Šrámková", y="1951–2020", st="fam", f=["* 1951 Staré Město pod Landštejnem (?)", "† 2020"], r=[],
            note="Údaj od Radka (vnuk). Provdaná Nawratová. Pocházela ze Starého Města pod Landštejnem."),
    8: dict(n="Jan Schramhauser", y="", st="fam", f=["mlynář v Dětříši (Dietreichs) u Starého Města pod Landštejnem po roce 1945 – Schramhauserův mlýn, dříve Rupův mlýn"], r=[],
            note="Údaj od Radka (pravnuk): otec dědy Jana. Mlýn v Dětříši získal až po válce, po odsunu Němců – odkud rodina přišla před rokem 1945, zatím nevíme. Mlýn = Ruppův (Spálený) mlýn / Hammermühle na Pstruhovci, kat. Kuní; zbořen vojskem 1984–85 (zanikleobce.cz, deník #5)."),
    9: dict(n="Marie Marešová", y="", st="fam", f=[], r=[],
            note="Údaj od Radka (pravnuk): matka dědy Jana (* 1937 Skořice), provdaná Schramhauserová, rozená Marešová."),
    10: dict(n="Jiří Strnad", y="", st="fam", f=[], r=[],
             note="Údaj od Radka (pravnuk): otec babičky Marie (roz. Strnadové)."),
    11: dict(n="Marie Strnadová", y="", st="fam", f=["žila v Nové Bystřice"], r=[],
             note="Údaj od Radka (pravnuk): matka babičky Marie (roz. Strnadové, nyní Schramhauserové). Strnadová je u ní nejspíš příjmení po manželovi – rodné příjmení zatím neznáme; upřesnit."),
    12: dict(n="Jiří Nawrat", y="", st="fam", f=[], r=[],
             note="Údaj od Radka (pravnuk): otec dědy Jiřího. Rodina z Karviné."),
    13: dict(n="Alžběta Nawratová (rodné příjmení ?)", y="", st="fam", f=[], r=[],
             note="Údaj od Radka (pravnuk): matka dědy Jiřího. Nawratová je příjmení po manželovi, rodné neznáme."),
    14: dict(n="František Šrámek", y="", st="fam", f=["pocházel z Votic"], r=[],
             note="Údaj od Radka (pravnuk): otec babičky Věry Šrámkové, pocházel z Votic."),
    15: dict(n="Marie Jelínková", y="", st="fam", f=["pocházela z Ratibořských Hor u Tábora, přistěhovala se do Starého Města pod Landštejnem"], r=[],
             note="Údaj od Radka (pravnuk): matka babičky Věry, provdaná Šrámková, za svobodna Jelínková. Rodina Jelinek z Deutsch-Bernschlag (deník #7) s ní tedy nejspíš nesouvisí."),
    16: dict(n="Johann (Jan) Schramhauser", y="", st="prob", f=["zedník (Maurer) ve Wenkerschlagu (Dolní Radouň) čp. 119, 1922"], r=["lodherov_snatek_svedek_johann_schramhauser_1922"],
             note="Pravděpodobný otec pradědy Jana: Radek to považuje za dost pravděpodobné; shoda jména a rodového domu Schramhauserů čp. 119. Přímý doklad (křest pradědy, sňatek rodičů) zatím chybí."),
}

# Rody = osm větví podle pradědečků a prababiček (čísla 8–15). Doplňte, jakmile je znáte:
# 8: ("Novákové", "Jedna věta, kdo to byli a odkud – ukáže se na webu u rodu."),
LINES = {
    8: ("Schramhauserové", "Po roce 1945 mlynáři v Dětříši u Starého Města pod Landštejnem; odkud rod přišel, hledáme."),
    9: ("Marešovi", "Rod prababičky Marie, matky dědy Jana Schramhausera."),
    10: ("Strnadovi", "Rod z Nové Bystřice."),
    12: ("Nawratové", "Rod z Karviné na Těšínsku."),
    14: ("Šrámkové", "Rod z Votic."),
    15: ("Jelínkovi", "Rod z Ratibořských Hor u Tábora."),
}

# Příbuzní mimo přímou linii (sourozenci, strýcové…): k = číslo předka, ke kterému patří.
# dict(k=16, n="Josef Novák (1865–1920)", t="Bratr Jana. Kovář v …", r=["klic_zapisu"])
SIDE = [
    dict(k=8, n="Jaroslav Schramhauser (asi 1941–2024)", t="Bratranec dědy Jana (* 1937) – nejspíš syn bratra pradědy Jana (stejné příjmení; neověřeno). Žil v Plzni, zemřel v pondělí 22. ledna 2024 ve věku 82 let (narozen tedy 1941 nebo začátkem 1942). Podle parte (dokumenty/parte_jaroslav_schramhauser_2024.jpg).", r=[]),
    dict(k=4, n="Marie Schramhauserová (provdaná Pěkná)", t="Sestra dědy Jana (* 1937). Za svobodna Schramhauserová, po sňatku Pěkná. Údaj od Radka.", r=[]),
]

# Rozpory a otevřené otázky (na web do „Co hledáme“) jako dvojice (otázka, odpověď). Odpověď začněte
# „Vyřešeno: …“ (na webu se skryje), „Hypotéza: …“ nebo „Otevřené: …“. Jde na web – nic citlivého.
# ("Kdy se narodil Jan Novák?", "Otevřené: rodina říká 1850, v Holicích 1848–1852 nenalezen.")
ISSUES = [
]

# Hypotézy o původu rodu nad rámec doložené linie (zobrazí se na stránce rodu):
# dict(rod=8, nadpis="Hypotéza: Novákové z Lhoty", text="…", polozky=[("Jan Novák", "kmotr 1681…")], zaznamy=["klic"])
HYPOTEZY = [
    dict(rod=8, nadpis="Hypotéza: Schramhauserové z farnosti Lodhéřov u Jindřichova Hradce",
         text="Rodina tušila původ „od Jindřichova Hradce, z Radouně“. V matrikách farnosti Lodhéřov (Dolní Radouň, Lodhéřov, Najdek, Studnice, Velký Ratmírov) žili v 19. století Schramhauserové v domě čp. 119 ve vsi Wenkerschlag = Dolní Radouň (potvrzeno, deník #22). Spojení s pradědou Janem zatím chybí.",
         polozky=[("Mathias Schramhauser (asi 1855)", "domkářův syn z Wenkerschlagu čp. 119, 1. 2. 1881 si vzal Theresii Kasperovou z Ringerschlagu čp. 76"),
                  ("Matthäus (Mathias) Schramhauser starší", "domkář ve Wenkerschlagu čp. 119, † před 1902; žena Anna roz. Dvořáková ze Studnice (Brunn) čp. 28; děti mj. Mathias (asi 1855, sňatek 1881) a Agnes (* XII/1861, provdaná Madlová, podruhé 1902); svědkem na svatbě ještě 5. 2. 1901 (Mathäus S., Häusler, Wenkerschlag 119 – starší, nebo už syn?)"),
                  ("děti Mathiase a Theresie (N Lodhéřov 1881–1889)", "Teresia * 23. 9. 1881 († 1885; otec tehdy zedník), Franz * 15. 8. 1885 (ženil se 28. 1. 1912, Vídeň?), Maria * 5. 4. 1888 († 4/1888), Maria * 21. 8. 1889 († 16. 9. 1890); syn Johann v knize 1880–1889 není → narozen nejspíš 1890 nebo později (kniha N 1890–1926 na MÚ J. Hradec)"),
                  ("Christof Schramhauser", "podruh (Inwohner) ve Wenkerschlagu čp. 119 (109?) – otec Johanny, provdané Tirgalové (Wenkerschlag 51); vztah k Matthäusovi nejasný; zřejmě i přípisek „Christoph Schramhauser“ v rejstříku oddaných"),
                  ("Johanna Siegelová roz. Schramhauserová", "z Wenkerschlagu čp. 119 – matka snoubenců 1902 a 1906"),
                  ("Antonia Hansalová roz. Schramhauserová", "z Wenkerschlagu čp. 15/35 – jiná větev; synové Martin (1872), Franz (1879), Johann (1883)"),
                  ("Agnes Schramhauserová", "z Wenkerschlagu čp. 119, provdaná Madlová v Lodhéřově (Riegerschlag 113); syn Karl Madl, kovář(?), * 27. 9. 1891, ženil se 12. 7. 1921"),
                  ("Johann Schramhauser, zedník", "Wenkerschlag čp. 119, 17. 1. 1922 svědkem na svatbě v Lodhéřově – možná praděda Jan (mlynář po 1945), nebo jeho otec či příbuzný"),
                  ("Christoph Schramhauser", "přípisek v rejstříku oddaných Lodhéřov 1807–1907, rok neznámý"),
                  ("rejstřík zemřelých Lodhéřov", "Schramhauser – Wenkerschlag 119: Anna 1846, (Catharina? 1855), […] 1885, Maria 1888 (čp. 118) a 1890, Anna 1893")],
         zaznamy=["lodherov_snatek_mathias_schramhauser_1881", "lodherov_snatek_agnes_schramhauser_1902", "dolni_radoun_krest_franz_schramhauser_1885", "lodherov_snatek_svedek_johann_schramhauser_1922"]),
]

# Předek v rodokmenu vícekrát (příbuzní rodiče): {alias: hlavní číslo}, např. {350: 140}
SAME = {}
