#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ARMETIS · Rating & Valuación de Catálogo Musical
=================================================
Mini-servidor construido SOLO con la librería estándar de Python (sin pip).

Qué hace:
  - Sirve la app (index.html y assets) en http://localhost:8000
  - Proxy a la API de Spotify (flujo client-credentials) en /api/spotify?q=<artista>
      -> resuelve el CORS y mantiene el client_secret fuera del navegador.
  - Si NO hay credenciales o la API falla -> responde datos MOCK deterministas
      para que el demo NUNCA se caiga en el escenario.

Uso:
  export SPOTIFY_CLIENT_ID=xxxx
  export SPOTIFY_CLIENT_SECRET=yyyy
  python3 server.py
  (o crea un config.json con {"client_id": "...", "client_secret": "..."})
"""
import os
import re
import json
import time
import base64
import urllib.request
import urllib.parse
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8000"))
HERE = os.path.dirname(os.path.abspath(__file__))
_token_cache = {"token": None, "exp": 0}


# ----------------------------------------------------------------------------
# Credenciales
# ----------------------------------------------------------------------------
def load_creds():
    """Lee credenciales de variables de entorno o de config.json (en ese orden)."""
    cid = os.environ.get("SPOTIFY_CLIENT_ID", "").strip()
    csec = os.environ.get("SPOTIFY_CLIENT_SECRET", "").strip()
    if not cid or not csec:
        p = os.path.join(HERE, "config.json")
        if os.path.exists(p):
            try:
                with open(p, encoding="utf-8") as f:
                    c = json.load(f)
                cid = cid or str(c.get("client_id", "")).strip()
                csec = csec or str(c.get("client_secret", "")).strip()
            except Exception:
                pass
    return cid, csec


# ----------------------------------------------------------------------------
# Spotify
# ----------------------------------------------------------------------------
def get_token(cid, csec):
    """Token client-credentials, cacheado hasta su expiración."""
    now = time.time()
    if _token_cache["token"] and _token_cache["exp"] > now + 10:
        return _token_cache["token"]
    auth = base64.b64encode(f"{cid}:{csec}".encode()).decode()
    body = urllib.parse.urlencode({"grant_type": "client_credentials"}).encode()
    req = urllib.request.Request(
        "https://accounts.spotify.com/api/token",
        data=body,
        headers={
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=12) as r:
        d = json.load(r)
    _token_cache["token"] = d["access_token"]
    _token_cache["exp"] = now + int(d.get("expires_in", 3600))
    return _token_cache["token"]


def api_get(url, token):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req, timeout=12) as r:
        return json.load(r)


def gather_catalog(aid, token, max_songs=25, max_albums=6):
    """Lista deduplicada de canciones del artista (álbumes -> tracks) con performers."""
    out, seen = [], set()
    try:
        albums = api_get(
            f"https://api.spotify.com/v1/artists/{aid}/albums?market=MX&limit={max_albums}"
            "&include_groups=album,single",
            token,
        ).get("items", [])
        for alb in albums:
            if len(out) >= max_songs:
                break
            tracks = api_get(
                f"https://api.spotify.com/v1/albums/{alb['id']}/tracks?market=MX&limit=50", token
            ).get("items", [])
            for t in tracks:
                nm = (t.get("name") or "").strip()
                key = nm.lower()
                if not nm or key in seen:
                    continue
                seen.add(key)
                performers = [ar.get("name") for ar in t.get("artists", [])]
                out.append({
                    "name": nm,
                    "performers": performers,
                    "collab": len(performers) > 1,
                    "album": alb.get("name", ""),
                    "release_date": alb.get("release_date", ""),
                })
                if len(out) >= max_songs:
                    break
    except Exception:
        pass
    return out


def extract_artist_id(q):
    """Extrae el ID de artista de una URL/URI de Spotify (o None si es texto)."""
    q = (q or "").strip()
    m = re.search(r"(?:artist[:/])([A-Za-z0-9]{22})", q)
    if m:
        return m.group(1)
    if re.fullmatch(r"[A-Za-z0-9]{22}", q):
        return q
    return None


def extract_track_id(q):
    q = (q or "").strip()
    m = re.search(r"(?:track[:/])([A-Za-z0-9]{22})", q)
    return m.group(1) if m else None


def mock_track(q, reason=""):
    name = q.strip().title() if q.strip() else "Canción Demo"
    return {"source": "mock", "mock_reason": reason, "id": "mock", "name": name,
            "artists": ["Artista Demo"], "collab": False, "album": "Sencillo",
            "release_date": "2024-01-01", "isrc": "", "image": ""}


def track_lookup(q):
    """Busca UNA canción por nombre o por URL/URI de Spotify."""
    cid, csec = load_creds()
    if not cid or not csec:
        return mock_track(q, "sin_credenciales")
    try:
        token = get_token(cid, csec)
        tid = extract_track_id(q)
        if not tid:
            su = "https://api.spotify.com/v1/search?" + urllib.parse.urlencode(
                {"q": q, "type": "track", "limit": 1, "market": "MX"})
            items = api_get(su, token).get("tracks", {}).get("items", [])
            if not items:
                return mock_track(q, "no_encontrado")
            tid = items[0]["id"]
        t = api_get(f"https://api.spotify.com/v1/tracks/{tid}", token)
        alb = t.get("album", {})
        return {
            "source": "spotify_live", "id": tid, "name": t.get("name", ""),
            "artists": [a.get("name") for a in t.get("artists", [])],
            "collab": len(t.get("artists", [])) > 1,
            "album": alb.get("name", ""), "release_date": alb.get("release_date", ""),
            "isrc": (t.get("external_ids") or {}).get("isrc", ""),
            "image": (alb.get("images") or [{}])[0].get("url", ""),
        }
    except Exception as e:
        return mock_track(q, "error_api:" + type(e).__name__)


def spotify_lookup(q):
    """Busca un artista por NOMBRE o por URL/URI de Spotify, y su catálogo. Cae a mock ante error."""
    cid, csec = load_creds()
    if not cid or not csec:
        return mock_artist(q, reason="sin_credenciales")
    try:
        token = get_token(cid, csec)
        aid = extract_artist_id(q)
        if aid:
            a = api_get(f"https://api.spotify.com/v1/artists/{aid}", token)
        else:
            search_url = "https://api.spotify.com/v1/search?" + urllib.parse.urlencode(
                {"q": q, "type": "artist", "limit": 1, "market": "MX"}
            )
            items = api_get(search_url, token).get("artists", {}).get("items", [])
            if not items:
                return mock_artist(q, reason="no_encontrado")
            a = items[0]
            aid = a["id"]
        # top-tracks es OPCIONAL: Spotify lo restringe (403) en apps Development/client-credentials.
        # Si falla, NO tumbamos el resultado: los datos clave (seguidores, popularidad) ya están.
        try:
            tracks = api_get(
                f"https://api.spotify.com/v1/artists/{aid}/top-tracks?market=MX", token
            ).get("tracks", [])
        except Exception:
            tracks = []
        catalog = gather_catalog(aid, token)
        fol = a.get("followers")
        fol_total = fol.get("total") if isinstance(fol, dict) else None
        return {
            "source": "spotify_live",
            "id": aid,
            "name": a.get("name", q),
            "followers": fol_total,
            "popularity": a.get("popularity"),
            "genres": a.get("genres") or [],
            "limited": (fol_total is None and a.get("popularity") is None),
            "image": (a.get("images") or [{}])[0].get("url", ""),
            "spotify_url": a.get("external_urls", {}).get("spotify", ""),
            "top_tracks": [
                {
                    "name": t.get("name", ""),
                    "popularity": t.get("popularity", 0),
                    "album": t.get("album", {}).get("name", ""),
                }
                for t in tracks[:10]
            ],
            "catalog": catalog,
        }
    except Exception as e:
        return mock_artist(q, reason=f"error_api:{type(e).__name__}")


def mock_artist(q, reason=""):
    """Datos plausibles y DETERMINISTAS (no aleatorios) derivados del nombre."""
    name = q.strip().title() if q.strip() else "Artista Demo"
    seed = sum(ord(c) for c in name) or 7
    followers = 40000 + (seed * 137) % 1200000
    popularity = 30 + seed % 55
    base = [
        "No Te Esperaba", "Mea Culpa", "Niebla en Llamas", "Flow Malandro",
        "Arráncame el Alma", "Como Dicen en el Rancho", "Vida", "El Corrido de Zaidita",
    ]
    tracks = [
        {"name": base[i % len(base)], "popularity": max(8, popularity - i * 4), "album": "Sencillo"}
        for i in range(8)
    ]
    collabs = {"Mea Culpa": ["Fato"], "Flow Malandro": ["Josel Bartol"], "El Corrido de Zaidita": ["Saida Rayas"]}
    mock_cat = []
    for i, nm in enumerate(base):
        performers = [name] + collabs.get(nm, [])
        mock_cat.append({
            "name": nm,
            "performers": performers,
            "collab": len(performers) > 1,
            "album": "Álbum I" if i % 2 else "Sencillo",
        })
    return {
        "source": "mock",
        "mock_reason": reason,
        "id": "mock",
        "name": name,
        "followers": followers,
        "popularity": popularity,
        "genres": ["regional mexicano", "pop"],
        "limited": False,
        "image": "",
        "spotify_url": "",
        "top_tracks": tracks,
        "catalog": mock_cat,
    }


# ----------------------------------------------------------------------------
# Servidor HTTP
# ----------------------------------------------------------------------------
MIME = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".json": "application/json; charset=utf-8",
}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)

        if parsed.path == "/api/spotify":
            qs = urllib.parse.parse_qs(parsed.query)
            q = (qs.get("q", [""])[0]).strip()
            data = spotify_lookup(q) if q else {"error": "falta parametro q"}
            return self._send(200, json.dumps(data, ensure_ascii=False))

        if parsed.path == "/api/track":
            qs = urllib.parse.parse_qs(parsed.query)
            q = (qs.get("q", [""])[0]).strip()
            data = track_lookup(q) if q else {"error": "falta parametro q"}
            return self._send(200, json.dumps(data, ensure_ascii=False))

        if parsed.path == "/api/health":
            cid, csec = load_creds()
            return self._send(200, json.dumps({"ok": True, "spotify_creds": bool(cid and csec)}))

        # Archivos estáticos (con protección contra path traversal)
        path = "/index.html" if parsed.path in ("/", "") else parsed.path
        fp = os.path.normpath(os.path.join(HERE, path.lstrip("/")))
        # Seguridad: nunca servir credenciales, código fuente ni archivos ocultos
        base = os.path.basename(fp).lower()
        if base in ("config.json", "config.example.json", "server.py") or base.startswith("."):
            return self._send(404, "No encontrado", "text/plain; charset=utf-8")
        if not fp.startswith(HERE) or not os.path.isfile(fp):
            return self._send(404, "No encontrado", "text/plain; charset=utf-8")
        ctype = MIME.get(os.path.splitext(fp)[1].lower(), "application/octet-stream")
        with open(fp, "rb") as f:
            return self._send(200, f.read(), ctype)

    def log_message(self, *args):
        pass  # servidor silencioso


if __name__ == "__main__":
    cid, csec = load_creds()
    estado = "CONECTADA ✓" if (cid and csec) else "sin credenciales → modo MOCK (demo seguro)"
    print("=" * 56)
    print("  ARMETIS · Rating & Valuación de Catálogo Musical")
    print("=" * 56)
    print(f"  Servidor:    http://localhost:{PORT}")
    print(f"  Spotify API: {estado}")
    print("  Detener:     Ctrl + C")
    print("=" * 56)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
