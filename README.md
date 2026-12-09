# cobralab-payments-docs

Documentación de API **ficticia** creada para las pruebas de QA de IonMind Sentinel (IONF-1583).
No corresponde a ningún servicio real; los dominios `*.example` no existen.

Publicada con GitHub Pages (rama `main`, carpeta raíz).

## Contenido

- `index.html`: guía (autenticación, idempotencia, paginación, errores, webhooks, rate limits, versionado).
- `reference.html`: referencia de la API, 35 endpoints en 12 recursos, con ancla por endpoint.
- `release-notes.html`: release notes (el texto de las entradas no se modifica).
- `openapi.json`: spec OpenAPI 3.0.3 con los mismos endpoints que el HTML.
- `assets/style.css`: estilos compartidos (HTML estático, sin JS ni recursos externos).

## Comprobación

```sh
python3 tools/check_endpoints.py
```

Compara el conjunto (método, ruta) de `openapi.json` con el del HTML; debe imprimir `MATCH`.
