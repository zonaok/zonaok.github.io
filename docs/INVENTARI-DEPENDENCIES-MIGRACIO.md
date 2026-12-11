# Inventari inicial de dependències

Branca de proves: dev/migration-layout. No activar workflows ni Pages.

## Fitxers inspeccionats

- index.html: zonaok-data.json, zonaok-actes.json, zonaok-tots-partits.json, zonaok-classificacions.json, zonaok-equivalencies-equips.json, imports/jugadors-master.json.gz; múltiples CSS i JS locals; enllaç de pujada al repositori original.
- app.js: zonaok-data.json, zonaok-actes.json, zonaok-sync-v5.js; enllaç de pujada al repositori original.
- jugadors-data.js: imports/jugadors-master.json.gz, imports/jugadors-anys.json, zonaok-tots-partits.json.
- zonaok-sync-v5.js: zonaok-data.json.
- manifest.webmanifest: icon-192.png, icon-512.png.
- zonaok-push-sw.js: icon-192.png; mantenir abast del service worker a l'arrel.
- favorits.html i jugadors.html: navegació i recursos compartits; mantenir URL d'entrada fins a proves de compatibilitat.

## Ordre proposat

1. Inventari complet de referències estàtiques i dinàmiques.
2. Moure primer recursos estàtics i actualitzar totes les referències en un únic commit a la branca de proves.
3. Mantenir rutes JSON fins que consumidors, importadors i workflows s'adaptin conjuntament.
4. Revisar accessos a repositoris privats i variables sense copiar secrets.
5. Executar proves de navegació, PWA, dades HC/HE i notificacions sense enviar push reals.
6. No fusionar fins a autorització i validació.

Inventari parcial; cap fitxer funcional mogut ni proves executades en aquest bloc.
