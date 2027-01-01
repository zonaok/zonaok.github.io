# Funcionament en paral·lel

Origen únic: `carlesjfontanillas-beep/ZonaOK` main. Cada cinc minuts es comprova el commit publicat a GitHub, sense consultar federacions. Només amb canvis (o desplegament pendent) es valida i replica l'arbre. Els workflows esportius es conserven a `preparacio/.github/workflows`, inactius. El web nou es construeix amb artefactes públics i les mateixes dades. Cloudflare comparteix els serveis i les dades existents: el 26/12 s'han habilitat i comprovat els dos orígens exactes a Push, Community, Stats i Trainings. No s'han modificat secrets ni s'han creat bases de dades, motors o enviaments duplicats. Consulta docs/PARALLEL-CORS.md a l'origen. No editar el mirall directament; qualsevol canvi independent atura la còpia per preservar-lo. La migració definitiva requereix verificar rutes, sincronització i notificacions, renovar còpies privades, adaptar destinacions i transferir un únic motor actiu.

26/12 23:13: Geoapify verificat a les dues webs (ruta HTTP 200; tercer origen 401). La configuració de publicació injecta el secret `ZONAOK_GEOAPIFY_NEW_DOMAIN_KEY` només al fitxer de l’artefacte web, no al repositori ni als logs. 23:16: nou catàleg de clubs i preparació de l’editor de programes en origen; es conserva el mateix Worker i base de dades.

27/12 08:07: primer cron real correcte (00:59) i segon correctes; GitHub ha executat els controls programats amb un interval superior als cinc minuts configurats. Revisió diària activada; mentre es valida la regularitat, els canvis que necessiten publicació immediata es poden sincronitzar amb el workflow manual. Origen publicat: tipografia comuna dels pop-ups i capçalera desplegable de Favorits a 60 px (`0294c66c`). El mirall ha de conservar el mateix commit i contingut públic.

- 27/12/2026, 11:02 CET: publicació dels sis resultats Aleví de Caldes 4x4 i punts confirmats per la graella; el programa D1 no es duplica ni es modifica, el lector combina només els resultats oficials amb identificadors i participants coincidents. Origen `6f3e145c37035062e1b3d641972c632f36a71a0e`.

- 27/12/2026, 11:55 CET: resultats de la fase de grups de Caldes Aleví (12/12) i classificació/encreuaments confirmats per les graelles; origen `33c0a455447ba4d9c94fc355ef23c6ae931749c8`.

- 2026-12-27 12:17 CET: font f0af95bab935e9349a83869851e815fd5a6fe8d5: resultats de les dues semifinals d’Aleví de Caldes i final ICE BREAKERS – La Picadinha confirmada; sincronització del catàleg públic.

- 2026-12-27 14:09 CET: font d6a5c2dc7f19c45f75e08927a15156eade20bc46: final Aleví 2–2, La Picadinha campiona per faltes directes; 8 resultats més de Benjamí i Infantil. Sincronització del catàleg i lectura del desempat.

- 2026-12-27 21:32 CET: font 89d66307d992f07e40fd2401ade1befbb012ccc8: 14 resultats nous i una correcció de punts a Caldes; 37/47 marcadors, classificacions definitives de grups i encreuaments confirmats de Benjamí i Infantil.

- 2026-12-27 21:37 CET: font f1d56a2ca230180c25b7fe437dea5a2ea44d9b95: lector compartit dels resultats oficials Horta, classificacions i quadre validats en proves locals sense dades fictícies a producció; prepara seguiment 2–3 de gener.

- 2026-12-27 22:02 CET: font bf7d4a4649f3951700f15cc47514dc06869c484c: resultats 5è–6è i 7è–8è Aleví Caldes, 39/47 marcadors.

- 2026-12-27 22:04 CET: font af88e523a0c13dc260563e0d44c73e8c8c0c374d: esquemes de torneig amb 5è–6è i 7è–8è a la mateixa fila, 3r–4t centrat a sota i final al final.

- 27/12/2026 22:35 CET — source `c3fb6a0957c959477e8ebd22567723a3047a88ca`: Inici revalida favorits quan Safari restaura la vista; protecció de recàrregues repetides, càrrega de jugadors a demanda, projecció del torneig verificada amb els cinc partits de La Picadinha (19 proves passades).

- 28/12/2026: sincronització de la tipografia i els noms d’equips de l’original (`9d65be80509bd9e254aff8bb8784712f95fa9be5`), sense modificar catàlegs ni activar un segon importador.

- 28/12/2026: correcció d’Inici amb càrregues tardanes de torneigs i còpies privades (`a3eeb1045c963a2e1ceffe62c5f4969d8ce3b6d7`); provada amb WebKit, sense modificar dades.

- 28/12/2026: sincronització de favorits de torneigs validada a dos dispositius de prova (origen 3d01289a6a0042c162acaa996280aa5ca41646b1); actualització del mirall sense segon importador.

- 28/12/2026: vinculació de dispositius amb lectura condicional i reintent temporal segur (origen afb373e86b1a07812c5e27f5d8998d826a484576).

29/12/2026 · Campus multisessió i agrupació setmanal de torneigs: sincronitza el canvi verificat a l’origen `2528118b54eb32aebd4d92e2190d11085e796158`. Es manté un únic motor d’importació.

- 29/12/2026: Favorits per campus i categories reals, publicació des de l'origen `0adbd138781688d7497d0f31a9360e507c3a5d1c`.

- 29/12/2026: selecció dels dies dels campus a Favorits i agenda, origen `458b9f4cff3057eb88d2e7a90e2e957fd6526a90`.

- 29/12/2026: activació de l’edició pública per dispositiu amb verificació del servidor, origen `a4b3660f2f5254be1a2d5eee362acae67f02771f`.

- 29/12/2026: calendari compartible a iPhone, format ICS corregit, origen `8a385d2f7a67264b6e9e14cb039c21026ddac8c8`.

- 29/12/2026: dates i hores del campus ajustades al visor de dues targetes, origen `788c7536beb6a6beff9db4a8cece0487df6f524f`.

- 29/12/2026: accés de codis al menú verificat pel servidor, origen `ab7f999c7999079293065a2db33cded91eb3b689`.

- 29/12/2026: Mes complet al resum de campus i a la setmana d’Inici; sincronització des del commit d’origen `502dd4a383d92c65d22782451d0d2bee5c1ff871`.

- 29/12/2026: avís de migració tancable al domini antic, en navegador i PWA; el domini nou no el mostra. Origen `b3efb6fa12df79f715f0138fc45b798edf78e11d`.

- 29/12/2026: l’avís de migració reapareix fins que es marca explícitament la casella «No tornar a mostrar aquest avís». Origen `814cfdbe7bcf49dda491cecead6ea457e28fc083`.

- 29/12/2026: més contrast visual de la casella de confirmació. Origen `f04431d4a3818ec78612ec7faa4107ab0a7fd7db`.

- 31/12/2026: sincronitza el grup de classificació de la fitxa de jugador mitjançant l’identificador oficial de l’equip. Origen `6e32268188c2d14017a82dca1ed371db4e3ab701`; no s’activa cap importació federativa.

- 01/01/2027: unifica l’exportació local de calendari dels partits de torneig i lliga des de l’origen `c8d037a1062c3f32d0028c576c6b0b054bce812d`.
