# Integració WS en la nova estructura

WS (World Skate) és un tercer àmbit independent, al mateix nivell que HC (FECAPA) i HE (RFEP).

## Estructura prevista

- dades/HC/, dades/HE/, dades/WS/
- importadors/HC/, importadors/HE/, importadors/WS/
- Identificadors i filtres separats HC, HE i WS; evitar col·lisions entre fonts.
- Agenda, resultats, actes, classificacions, jugadors i directe: arquitectura comuna, disponibilitat segons dades verificades de cada font.
- Favorits, notificacions, navegació i components visuals compartits.
- Preveure importador WS independent i proves pròpies. No crear ni activar workflows WS fins a validació.
- Coordinar la integració existent a dev/ws-integration del repositori original abans de moure o fusionar codi. No modificar aquella branca ni producció des d'aquest bloc.
- Preservar les rutes existents HC/HE fins a adaptar tots els consumidors.

Aquest document defineix l'arquitectura prevista; no implica que les funcionalitats WS estiguin implementades o verificades.
