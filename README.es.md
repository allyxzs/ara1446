<p align="center"><img src="assets/demo.gif" alt="ARA 1446 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1446 logo" width="120"></p>

# ARA 1446 — Planetary Weather

**Tarjetas de clima para cada planeta — temperatura, presión, viento y cielo, comparados lado a lado en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1446/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1446 compara el clima y las atmósferas de los ocho planetas: temperatura media/mínima/máxima, presión en superficie, vientos máximos, composición atmosférica, gravedad y duración del día. Elige planetas para comparar extremos, presión frente a la Tierra, categorías de viento y una nota sencilla sobre el traje necesario en cada mundo.

- Tarjetas de clima planetario con temperaturas grandes y píldoras de atmósfera
- Motor de comparación: más caliente/frío/ventoso, presión vs Tierra, amplitud térmica
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión
- Gráfico de temperatura media generado por el propio código

## Interfaz

![ARA 1446](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1446 demo
./bin/ara1446 compare exemplo/planets.json
./bin/ara1446 grafico assets/grafico.svg
./bin/ara1446 serve   # http://127.0.0.1:14460
make check
```

## Demo determinista

```text
ARA 1446 — Planetary Weather (demo, 2026-12-18)
- Mercury  mean   167°C  range -173..427°C  pressure 0.0 bar  wind 0 km/h (airless)
- Venus    mean   464°C  range 437..497°C  pressure 92.0 bar  wind 360 km/h (hurricane-plus)
- Earth    mean    15°C  range -89..58°C  pressure 1.0 bar  wind 408 km/h (hurricane-plus)
- Mars     mean   -63°C  range -140..30°C  pressure 0.006 bar  wind 100 km/h (storm)
- Jupiter  mean  -110°C  range -160..-100°C  pressure 1.0 bar  wind 620 km/h (supersonic-jet)
- Saturn   mean  -140°C  range -175..-110°C  pressure 1.0 bar  wind 1800 km/h (supersonic-jet)
- Uranus   mean  -195°C  range -224..-180°C  pressure 1.0 bar  wind 900 km/h (supersonic-jet)
- Neptune  mean  -200°C  range -218..-190°C  pressure 1.0 bar  wind 2100 km/h (supersonic-jet)
8 planets · hottest Venus 464°C · coldest Neptune -200°C · gap 664°C · windiest Neptune 2100 km/h
```

## Ejemplo de entrada

Ver [`exemplo/`](exemplo/) — datos de referencia fijos (2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1446","porta":14460}` — comprobación de salud |
| GET | `/api/demo` | datos de la demo determinista |
| POST | `/api/compare` | comando principal (JSON entra, JSON sale) |

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo, la CLI/API y la regla trilingüe (diccionarios EN/PT/ES con las mismas claves, selector de idioma, tres README enlazados).

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:14460`, sin red externa, sin CDN y sin telemetría. Solo biblioteca estándar, cero dependencias.

## Límites honestos

Los valores son promedios planetarios publicados (estilo ficha de la NASA), no pronósticos en vivo: no hay fuente de clima ni red externa. Las condiciones reales varían según lugar, estación y altitud — úsalo como comparación educativa, no planificación de misión.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
