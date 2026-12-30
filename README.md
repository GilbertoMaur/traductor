# Traductor sin internet

App web para iPhone: español a alemán, alemán de Austria, suizo alemán (aproximado) e inglés, y de alemán o inglés a español. Después de la primera descarga funciona sin conexión.

Código fuente en `fuente/`.

## Licencias de terceros

- Motor [Bergamot Translator](https://github.com/browsermt/bergamot-translator) (`engine/`), MPL 2.0. `engine/worker.js` está modificado para leer los modelos guardados en el teléfono.
- Modelos de traducción de [Mozilla Firefox Translations](https://github.com/mozilla/translations) (`models/`), MPL 2.0.
- Pronunciación generada con eSpeak NG y listas de palabras de wordfreq (CC BY-SA 4.0).
