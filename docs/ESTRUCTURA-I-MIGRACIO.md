# Estructura i migració de ZonaOK

Estat: proposta pendent de migració i proves. No activar Pages ni importacions noves fins a validació.

## Estructura objectiu

- `app/`: general, agenda, resultats, actes, classificacions, jugadors, favorits, pronostics.
- `assets/`: icones, imatges i estils compartits.
- `dades/HC/`, `dades/HE/`, `dades/comuns/`: dades publicables, segregades per origen i funció.
- `importadors/HC/`, `importadors/HE/`, `importadors/comuns/`, `importadors/supervisors/`.
- `notificacions/`: client, servidor i Cloudflare.
- `.github/workflows/`: només workflows revisats i preparats per a execució; no activar importadors duplicats durant proves.
- `tests/`, `docs/`, `schemas/`.
- `arxiu/`: versions antigues, workflows retirats, importadors obsolets, dades històriques i proves puntuals. Excloure del desplegament web. No copiar material sensible al repositori públic.
- Arrel: index.html, manifest.webmanifest, README.md, altres punts d'entrada i service workers que requereixin abast global.

## Regles

1. Inventariar fitxers i dependències abans de moure'ls; no inferir que un fitxer és obsolet únicament pel nom.
2. Mantenir els repositoris originals intactes. Copiar primer a la destinació i verificar SHA.
3. Adaptar HTML, JS, CSS, fetch, imports Python, manifest, service workers, tests i workflows de manera coordinada.
4. Mantenir les dades privades exclusivament a ZonaOK-Dades privat. No copiar secrets.
5. Arxivar workflows antics fora de .github/workflows. Els workflows nous d'importació han de romandre inactius fins al canvi de motor.
6. Publicar només els fitxers necessaris de la web. Verificar absència de rutes trencades i que arxiu, importadors i fitxers no publicables queden fora de l'artefacte Pages.
7. FECAPA i RFEP continuen sent les fonts esportives exclusives; un sol motor actiu durant proves. Sincronització unidireccional des de l'original.
8. Provar HC, HE, PWA, favorits, pronòstics, jugadors, notificacions i sincronització abans del canvi definitiu.
