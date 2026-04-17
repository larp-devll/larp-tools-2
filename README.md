# LARP TOOLS v69.420

> *“Information is the sharpest blade. Wield accordingly.”*

![Version](https://img.shields.io/badge/version-69.420-critical?style=for-the-badge)
![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/license-LARP--MIT-darkred?style=for-the-badge)
![Clearance](https://img.shields.io/badge/clearance-OMEGA-black?style=for-the-badge)
![Modules](https://img.shields.io/badge/modules-16-red?style=for-the-badge)
![Status](https://img.shields.io/badge/status-OPERATIONAL-brightgreen?style=for-the-badge)

```
██╗      █████╗ ██████╗ ██████╗     ████████╗ ██████╗  ██████╗ ██╗     ███████╗
██║     ██╔══██╗██╔══██╗██╔══██╗    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██╔════╝
██║     ███████║██████╔╝██████╔╝       ██║   ██║   ██║██║   ██║██║     ███████╗
██║     ██╔══██║██╔══██╗██╔═══╝        ██║   ██║   ██║██║   ██║██║     ╚════██║
███████╗██║  ██║██║  ██║██║            ██║   ╚██████╔╝╚██████╔╝███████╗███████║
╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝            ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚══════╝
```

-----

## Overview

**LARP TOOLS** is a terminal-based OSINT and reconnaissance suite built for operators who move in the overlap between live-action intelligence roleplay and real-world digital investigation methodology. It combines a dark, professional interface with 16 modular recon tools — from username enumeration to persona graph mapping — all delivered through a rich, immersive terminal experience.

LARP TOOLS v69.420 operates at **OMEGA clearance level**. It is designed for LARP environments, tabletop OSINT training simulations, and anyone who wants their terminal to look like it belongs in a classified briefing room.

-----

## Modules

|ID|Module                        |Clearance |Description                                                     |
|--|------------------------------|----------|----------------------------------------------------------------|
|01|Username Deep LARP            |OMEGA     |Multi-platform identity resolution across 847 indexed surfaces  |
|02|Email Tracer — Medieval Ed.   |HIGH      |DNS interrogation, MX analysis, breach correlation              |
|03|Phone Number Reality Breaker  |MAXIMUM   |Carrier resolution, HLR lookup, geolocation estimate            |
|04|IP Address LARP Trace         |EPIC      |ASN mapping, BGP routing, threat intelligence overlay           |
|05|Social Media Recon Sim 3000   |COVERT    |Cross-platform footprint aggregation and behavioral profiling   |
|06|Facial Recognition LARP Vision|ALPHA     |128-layer biometric matching and cross-reference engine         |
|07|Government Database Access    |SHADOW    |Restricted registry penetration layer with passive fallback     |
|08|Dark Web Scraper — Onion Ed.  |DARK      |.onion surface indexing via multi-hop circuit routing           |
|09|Crypto Wallet LARP Tracker    |CRYPTO    |Blockchain forensics, transaction graph analysis, OFAC screening|
|10|Password Cracker LARP Edition |BRUTE     |Multi-vector hash analysis: dictionary, brute, rainbow, mutation|
|11|Ghost OSINT — Persona Tracker |PHANTOM   |Deep alias correlation and behavioral signal extraction         |
|12|Maternal Intelligence Module  |TOP SECRET|The most accurate intelligence network known to exist           |
|13|Network Vulnerability Scanner |PENTEST   |Passive port enumeration and CVE correlation engine             |
|14|Metadata Extractor Pro        |FORENSIC  |EXIF, PDF, and document artifact forensic analysis              |
|15|OSINT Timeline Builder        |SIGMA     |Chronological event reconstruction from open-source data        |
|16|Persona Mapper — Dark Edition |OMEGA     |Multi-identity graph analysis with probabilistic attribution    |

-----

## Installation

```bash
git clone https://github.com/tu/larp-tools.git
cd larp-tools
pip install -r requirements.txt
python larptools.py
```

### System Requirements

- Python 3.10+
- colorama >= 0.4.6
- rich >= 13.0.0
- Terminal with 256-color support (recommended: Alacritty, iTerm2, Windows Terminal)
- 80-column width minimum — wider is better

-----

## Usage

```bash
# Standard launch
python larptools.py

# Engage maximum LARP immersion protocol
python larptools.py --larp-mode

# Operational security briefing
python larptools.py --ghost

# System integrity visualization
python larptools.py --matrix

# Passive self-reconnaissance report
python larptools.py --recon

# Environmental recalibration advisory
python larptools.py --touch-grass

# Contemplative mode
python larptools.py --void

# Operator support protocol (confidential)
python larptools.py --cry
```

-----

## Architecture

```
larp-tools/
├── README.md           — This document
├── larptools.py        — Core suite (16 modules + 7 secret commands)
├── requirements.txt    — Minimal dependency manifest
└── .github/
    └── workflows/
        └── ci.yml      — Pipeline configuration
```

All intelligence processing occurs client-side. No external connections are established. No telemetry is collected. No data leaves the operator’s machine.

-----

## Secret Commands

Seven secret command-line flags exist beyond the standard interface. They are documented partially in `--help`. The rest are for operators who read the source.

Known flags: `--larp-mode`, `--ghost`, `--matrix`, `--recon`, `--touch-grass`, `--void`, `--cry`.

Each serves a distinct operational or operator-welfare purpose. `--cry` is the only one that matters unconditionally.

-----

## Contributing

Pull requests are welcome. Requirements for module contributions:

1. Output must feel like it came from a classified terminal
1. Progress sequences must include at least one dramatic pause
1. Dark color scheme adherence — red, cyan, white on black
1. LARP aesthetic maintained at all times
1. No external network calls

-----

## License

MIT License — with LARP Commons spirit:

> Use this code for any purpose that respects others’ dignity and the law. The LARP is the medium, not the excuse.

-----

## Operator Notes

LARP TOOLS operates as a simulation and training interface. It does not establish real network connections, access real databases, or collect real data. It is an immersive terminal experience for OSINT roleplay, cybersecurity education simulation, and operator aesthetics.

If you’re building real OSINT workflows, there are professional and ethical tools for that. This is not one of them — it’s better dressed.

-----

<div align="center">

**LARP TOOLS v69.420 — OMEGA CLEARANCE**

*“The best intelligence comes from a clear head and a dark terminal.”*

</div>