# Poznámky pro správce skillu „rodokmen“

Sem Claude průběžně zapisuje, co by se mělo ve skillu zlepšit: chyby nástrojů, nové archivy a postupy, nápady.
Jen technické věci, žádné údaje o rodině. Nic se neposílá automaticky – když budete chtít, Claude poznámky vypíše
a vy je zkopírujete do e-mailu na sarsonj@gmail.com. Klidně připište i vlastní zkušenosti – užitečné změny autor rád
zapracuje do skillu, aby je měli i ostatní. Děkujeme!


- Cloudová session (claude.ai/code): `/plugin` tam nejde – skill funguje zkopírovaný do `.claude/skills/rodokmen/` v repozitáři.
  Síť prostředí archivy ve výchozím stavu blokuje; pro SOA Třeboň stačilo povolit host `digi.ceskearchivy.cz`
  (dlaždice jdou ze stejného hostu). Playwright MCP v cloudu není, ale předinstalovaný Chromium + `require('playwright')`
  ve vlastním skriptu (headless, pauzy 6–8 s) stránky archivu načte.
- SOA Třeboň, stránka obce: anglické rozhraní („PARISH REGISTERS“ → tlačítko „LIST“ volá
  `ot_mat("/pages/klicova/klicmaterial1.php?typ=2")`); seznam knih se načte do rámu `invframe`, ne `ram_obsah`.
- SOA Třeboň má před snímky ověření ALTCHA z hostu `gatecha.ceskearchivy.cz` (2026-11). Při omezené síti nutno povolit
  i tento host, jinak „Verification failed“ (fetch selže) – vypadá to jako blokace, ale je to jen síť. Doplnit do portaly.md.
- SOA Třeboň: tlačítka v levém menu stránky obce jsou bez textu; spolehlivé je zavolat v rámu `ram_obsah`
  `ot_mat("/pages/klicova/klicmaterial1.php?typ=2")` (matriky, seznam) nebo `ot_mat("/pages/indexes_general.php?menu2=4")`
  (rejstříky); výsledek se načte do rámu `invframe`. Číslo knihy pro adresu snímku je v `onclick="otevri('menu=3&id=<kniha>')"` řádku.
- Porta fontium (portafontium.py) v cloudu po povolení hostu www.portafontium.eu funguje bez prohlížeče; `snimek … nahled`
  stačí na čtení tištěných indexů (záložky písmen na okraji – rychlá orientace).
- Geneteka API (getAct.php) v cloudu po povolení hostu funguje; u častého příjmení vrací jen pár řádků při recordsTotal v řádu stovek
  (známá past) – bez filtru farnosti je výsledek jen orientační.
