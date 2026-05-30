# PITCH · ARMETIS — Rating & Valuación de Catálogo Musical
**Hackathon Legal (Lawgic) · 2 minutos · Lic. Humberto Cruz — Armetis Legal**

---

## Gancho (10s)
> *"Un catálogo musical es una acción: tiene valor nominal… y valor especulativo.
> Pero su precio no lo fija solo Spotify — lo fija el derecho. Y nadie le había puesto número a eso."*

## 1 · Problema (20s)
Los catálogos musicales se compran, venden e invierten como activos financieros (Hipgnosis, Concord, Primary Wave).
Su valor depende de **dos cosas que hoy viven separadas**:
- **El flujo** — cuánto suena (streaming).
- **La propiedad** — si la PI está limpia: ¿obras registradas? ¿splits firmados? ¿cadena de título? ¿marca?

El abogado de PI crea valor enorme ahí… pero **invisible y sin precio**. El artista no lo entiende y no lo paga bien.

## 2 · La idea (20s)
Una **calificadora crediticia para catálogos musicales**: rating **AAA→D** que une los dos mundos.
> **Spotify te dice cuánto suena. El derecho te dice cuánto es tuyo y vendible.**

## 3 · Demo en vivo (45s) — *el momento*
1. Escribo un artista → **Spotify EN VIVO** trae su **identidad y foto reales**.
2. Capturo **oyentes mensuales** (de Spotify for Artists) — ej. **500,000**.
3. Meto el **diagnóstico jurídico** (mi criterio de abogado): obras INDAUTOR, fonogramas, splits, reserva, SACM.
4. **Clic en `▼ Catálogo sucio`** → **B · $2.1M MXN** (grado especulativo).
5. **Clic en `▲ Grado inversión`** → **AAA · $5.05M MXN**.

> *"Mismo artista. Mismo streaming. Lo único que cambió fue la higiene jurídica:
> de grado especulativo (B) a grado inversión (AAA), de $2.1M a $5.05M.
> **El valor se duplicó — y ese delta lo crea el abogado de PI. Ahora, medible.**"*

> 💡 Las cifras **escalan con los oyentes reales**: 250k → $1.0M/$2.5M · 1.5M → $6.3M/$15.2M.

## 4 · No es solo diagnóstico: es el plan (20s)
La app genera el **plan de acción** calcado a la metodología real de Armetis (el "Plan Artista", 4 frentes):
registrar obras en INDAUTOR · firmar splits · regularizar cesiones · reserva/marca del nombre · alta SACM —
**cada paso con su uplift en valor y en rating.** Es una cotización de servicios convertida en **tesis de inversión**.

## 5 · Modelo de negocio (15s)
- **Despacho:** convierte "te cobro X por trámites" en "subo tu catálogo de CCC a AA y vale +$1.5M". Vende el diagnóstico **y** la remediación (los servicios legales).
- **Artista / inversionista / disquera:** **due diligence instantáneo** antes de firmar, comprar o invertir.

## 6 · Cierre (10s)
> *"Construido en 2 horas. Corre local, con Spotify en vivo. El derecho de propiedad intelectual, por fin, con precio."*

---

## Defensibilidad (por qué nosotros)
- **Corpus real:** 50+ clientes, cientos de registros INDAUTOR, decenas de contratos (CPS, splits, coproducción, edición).
- **Metodología propia:** el "Plan Artista" de Armetis ya es un producto probado.
- **El puente único:** abogado de PI musical **+** formación en finanzas. Casi nadie tiene las dos.

## Preguntas probables (y respuestas)
- **¿De dónde sale el valor nominal?** DCF simple de regalías (oyentes × streams × tarifa × múltiplo). **Supuestos visibles y editables** — no es caja negra.
- **¿Por qué capturas los oyentes a mano?** La API de Spotify en *Development mode* **restringe las métricas** (followers/streams) — solo entrega identidad y foto; *Extended Quota Mode* (requiere aprobación de Spotify) las autollenaría. El dato fino se lee de **Spotify for Artists**. Conocer esa restricción es parte del rigor técnico.
- **¿Es un avalúo formal?** No — **estimación orientativa para asesoría**, con disclaimer explícito. El valor está en el *diagnóstico relativo* y el plan.
- **¿Por qué el peso legal (55%) > financiero (45%)?** Porque el streaming fija el flujo, pero la **defensibilidad/transferibilidad** del activo (lo que un comprador financia) es jurídica.

## Demo — checklist técnico
1. `python3 server.py` → http://localhost:8000
2. (Opcional) `config.json` con llaves Spotify → badge **SPOTIFY EN VIVO**.
3. Botones `▼ Catálogo sucio` / `▲ Grado inversión` para el golpe de efecto.
4. `Exportar ficha` imprime la tarjeta de rating (PDF) para dejarle al cliente.
