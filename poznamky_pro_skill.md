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
