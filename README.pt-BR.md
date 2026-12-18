<p align="center"><img src="assets/demo.gif" alt="ARA 1446 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1446 logo" width="120"></p>

# ARA 1446 — Planetary Weather

**Cartões de clima para cada planeta — temperatura, pressão, vento e céu, comparados lado a lado na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1446/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1446 compara o clima e as atmosferas dos oito planetas: temperatura média/mínima/máxima, pressão na superfície, ventos máximos, composição da atmosfera, gravidade e duração do dia. Escolha planetas para comparar extremos, pressão em relação à Terra, categorias de vento e uma nota simples sobre o traje necessário em cada mundo.

- Cartões de clima planetário com temperaturas grandes e pílulas de atmosfera
- Motor de comparação: mais quente/frio/ventoso, pressão vs Terra, amplitude térmica
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline
- Gráfico de temperatura média gerado pelo próprio código

## Interface

![ARA 1446](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1446 demo
./bin/ara1446 compare exemplo/planets.json
./bin/ara1446 grafico assets/grafico.svg
./bin/ara1446 serve   # http://127.0.0.1:14460
make check
```

## Demo determinística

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

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados de referência fixos (2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1446","porta":14460}` — verificação de saúde |
| GET | `/api/demo` | dados da demo determinística |
| POST | `/api/compare` | comando principal (JSON entra, JSON sai) |

## Testes

```bash
make check
```

Os testes cobrem o núcleo, a CLI/API e a regra trilíngue (dicionários EN/PT/ES com as mesmas chaves, seletor de idioma, três READMEs linkados).

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:14460`, sem rede externa, sem CDN e sem telemetria. Só biblioteca padrão, zero dependências.

## Limites honestos

Os valores são médias planetárias publicadas (estilo ficha da NASA), não previsões ao vivo: não há feed de clima nem rede externa. As condições reais variam por lugar, estação e altitude — trate como comparação educativa, não planejamento de missão.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
