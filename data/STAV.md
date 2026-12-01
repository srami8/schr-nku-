# Stav rodokmenu a pravidla práce

Tento soubor je vstupní bod. Po každém restartu (nová konverzace, zkrácený kontext) ho Claude čte jako první,
pak konec `research_log.md` a sekci „Rozpracováno“.

## Pro koho
- Výchozí osoba: Radek Schramhauser, * 1993 (místo narození zatím neuvedeno)
- Kdo s Claudem pracuje a jak chce komunikovat: Radek sám, česky, stručně. Pracuje v cloudové session
  (claude.ai/code) – projekt je v git repozitáři, po každém kroku uložit a pushnout.

## Kde co je
| Soubor | Obsah |
|---|---|
| `data/osoby.py` | Přímí předci podle Kekulého čísla + rody, boční příbuzní, otevřené otázky, hypotézy. |
| `data/zaznamy.json` | Každý použitý zápis z matriky (klíč = název obrázku). |
| `data/svazky.json` | Matriční svazky (archiv, signatura, odkaz). |
| `data/prepisy.json` | Přepis originálu a český překlad každého zápisu. |
| `data/zvyrazneni.json` | Rámečky – které místo výřezu čteme. |
| `data/research_log.md` | Deník VŠECH hledání, i neúspěšných. |
| `data/udaje_od_rodiny.md` | Co řekla rodina, rodinné dokumenty. |
| `data/zajimavosti.md`, `data/pribeh.md` | Texty na web. |
| `data/archivni_dotazy.md` | Co by šlo zjistit jen v archivu. |
| `data/mista.json`, `data/dokumenty.json`, `data/web.json` | Mapa, rodinné fotky a dokumenty, nastavení webu. |
| `vyrezy/`, `zdroje/` | Výřezy zápisů pro web (1800 px) a v plném rozlišení. |
| `dokumenty/` | Rodinné dokumenty a fotky od uživatele (originály). |
| `pracovni/` | Pracovní soubory (stažené stránky, kontrolní obrázky) – nejdou na web. |
| `web/` | Rodinný web. `cd web && npm run nahled` (data + sestavení + náhled); po změně dat stačí `npm run data && npm run build`. |

## Pravidla
1. Než něco ohlásím jako nové, prohledám `osoby.py`, `zaznamy.json` a `research_log.md` (jméno, místo, rok).
2. Údaj je „doloženo“ (doc) jen tehdy, když jsem ho přečetl přímo na snímku. Čtení od pomocníků ověřím sám.
3. Každé hledání (i neúspěšné) zapíšu do `research_log.md`.
4. Nejistá čtení označím (?) – nic nedomýšlím.
5. Ke každému novému zápisu: výřez (`tools/vyrez.py`), rámeček (`tools/ramecek.py`) a přepis s překladem.
6. Po změně dat spustím `python3 -I tools/kontrola.py`.
7. **Příjmení Schramhauser se píše vždy se SCH** (Schramhauser, Schramhauserová) – i když Radkova zpráva
   napíše „Šramhauser“, „Šramouzer“ apod. (přepis z hlasu). Nikdy nezapisovat se Š.

## Rozpracováno (aktualizovat průběžně)
- Fáze 1 (rozhovor s rodinou): známe Radka, rodiče, prarodiče (4–7; babička Marie 5 žije) a část
  pradědečků (8, 11, 12, 13, 14/15 jen příjmení; 14 = otec babičky Věry, potvrzeno). Otevřené: rodné
  příjmení Marie Strnadové (11) a jméno jejího muže (10, asi Strnad); doporučit rozhovor s babičkou Marií.
- Archivy: Schramhauserovi a Strnadovi → SOA Třeboň; Nawratovi (Karviná) → Zemský archiv v Opavě
  (jen v prohlížeči Claude in Chrome); Šrámkovi (Staré Město pod Landštejnem) → SOA Třeboň.
- Síť: prostředí „schr-nku-“ povoluje digi.ceskearchivy.cz (SOA Třeboň); prohlížeč = Playwright skript
  (Chromium headless) ve scratchpadu. Ostatní archivy blokované. ZA Opava (Karviná) vyžaduje Claude in Chrome
  + CAPTCHA – v cloudu nejde, Nawratovi přes snímky od Radka nebo FamilySearch.
- Staré Město: online N do 1902, O do 1898, Z do 1937 (kn. 15A); novější na MÚ Nová Bystřice (deník #1).
- Schramhauserovi: mlýn v Dětříši (Dietreichs) získali až po roce 1945 → zjistit, odkud přišli (zeptat se babičky
  Marie: kde se narodil děda Jan 1937, kde žila rodina za války). Kniha zemřelých 15A (1905–1937) celá prošlá, Schramhauser/Šrámek/Strnad nenalezeni (deník #6, #7, #9);
  stopa Jelinek (Deutsch-Bernschlag 10, deník #7); mlýn Dietreichs čp. 1 v r. 1927 (deník #9).
- Šrámkovi: František Šrámek z Votic (SOA Praha – eBadatelna, jen prohlížeč, host zatím neodblokovaný);
  Marie Jelínková z Ratibořských Hor (SOA Třeboň, digi.ceskearchivy.cz/RatiborskeHory).
- Doporučeno Radkovi: zeptat se Jiřího Schramhausera (Plzeň; syn Jaroslava, bratrance dědy Jana) na rodinné dokumenty – sňatek
  Jan Schramhauser × Marie Marešová, odkud byla Marie Marešová, rodné listy dědy Jana a jeho sourozenců.
- Nová Bystřice: online N do 1913, O do 1937 (26B s indexem), Z do 1939 (33A s indexem) – deník #8. Další krok:
  rejstřík Z 1915–1939 a O 1934–1937 na Strnady.
