# Kurilnica P18

Stran za vnos odčitkov kurilnice (peč G201, kotel G125, trije krogi).
Odčitki se shranijo v zasebni repo `kurilnica-podatki` (`odcitki.csv`).

- `index.html`, `sw.js`: objavljena stran
- `src/`: izvor; `python3 src/build.py jureeruj kurilnica-podatki` iz mape `src` zgradi `index.html`

- `qr.html`: natisljiv list z eno QR kodo: odpre vnos in telefon prijavi (žeton vzame iz telefona, nikamor ga ne pošlje)
- `qrcode.js`: QR Code Generator, Kazuhiko Arase, licenca MIT
