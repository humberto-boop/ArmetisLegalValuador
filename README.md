# ARMETIS · Rating & Valuación de Catálogo Musical

> El puente entre la **higiene jurídica** y el **valor** de un catálogo musical.
> Proyecto del Hackathon Legal (Lawgic) — Armetis Legal.

## La idea en una frase
**Spotify te dice cuánto *suena* un artista; el derecho te dice cuánto de eso es *tuyo y vendible*.**
Esta herramienta combina ambos en una sola ficha: estima el **valor del catálogo** (como un activo) y lo
**re-califica (AAA→D) según la limpieza jurídica** de la propiedad intelectual — y genera el **plan de acción**
para subir de rating, calcado a la metodología "Plan Artista" de Armetis (4 frentes).

## Cómo correr (60 segundos)
```bash
cd "armetis-rating"
python3 server.py
# abre http://localhost:8000
```
Solo necesita **Python 3** (sin pip, sin Node). Corre en **modo MOCK** de inmediato (el demo nunca se cae).

### Conectar Spotify en vivo (opcional)
1. https://developer.spotify.com/dashboard → *Create app* (redirect URI `http://localhost:8000`).
2. Copia `config.example.json` → `config.json` y pega tu **Client ID** y **Client Secret**.
   (o exporta `SPOTIFY_CLIENT_ID` / `SPOTIFY_CLIENT_SECRET` como variables de entorno.)
3. Reinicia `python3 server.py`. El badge mostrará **SPOTIFY EN VIVO**.

## Qué hace
- **① Datos de mercado** — trae seguidores, popularidad y top tracks vía Spotify. *Monthly listeners* editable
  (la API pública no lo expone; se estima y el abogado lo afina).
- **② Higiene jurídica** — el criterio del abogado: % de obras registradas en INDAUTOR, fonogramas con cadena
  de título limpia, splits firmados, reserva/marca del nombre, contratos vigentes, alta en SACM.
- **Rating & valuación** — valor nominal (DCF de regalías) × **factor legal** (0.45–1.30) → valor ajustado +
  banda especulativa ("como una acción") + letra **AAA…D**.
- **Plan de acción** — cada hueco jurídico se vuelve un servicio Armetis con su **uplift en $ y en rating**.

## Metodología (transparente)
```
valor_nominal   = oyentes_mes × streams/oyente × 12 × USD_por_stream × múltiplo
factor_legal    = 0.45 + (score_jurídico/100) × 0.85      # 0.45 (basura) → 1.30 (grado inversión)
valor_ajustado  = valor_nominal × factor_legal × tipo_de_cambio
rating          = 45% score_financiero + 55% score_jurídico  → AAA…D
```
Todos los supuestos son **editables** en la UI (sección "Supuestos del modelo financiero").

## Arquitectura
- `server.py` — servidor de librería estándar de Python: sirve la app + proxy Spotify (oculta el secret, resuelve
  CORS) con **fallback mock** automático.
- `index.html` — app autocontenida (HTML/CSS/JS, sin build). Toda la lógica de valuación vive aquí.
- `config.json` — credenciales Spotify (opcional).

## Disclaimer
Estimación orientativa para asesoría legal. **No es un avalúo formal** ni una recomendación de inversión.
Los parámetros deben calibrarse por caso. © Armetis Legal.

## Roadmap post-hackathon
1. Importar el catálogo INDAUTOR real (cientos de `cert_*.pdf`) → índice consultable por cliente/obra.
2. Conectar Spotify for Artists (CSV/export) para regalías reales en vez de estimadas.
3. Generar el "Plan Artista" en .docx automáticamente desde el plan de acción (ya existe el skill de cotizaciones).
4. Vault de Music Business en Obsidian como cerebro de conocimiento del despacho.
