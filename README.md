# Python Network Inventory

**An authorization-first TCP inventory scanner for small, explicitly scoped networks.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Network Security](https://img.shields.io/badge/Focus-Network%20Security-1679A7) ![License](https://img.shields.io/badge/License-MIT-blue)

## Overview
Checks selected TCP ports on a supplied IP address or CIDR range and reports reachable services. Designed for defensive inventory and learning—not exploitation.

## Features
- Validates IP address and CIDR input
- Limits CIDR expansion to 256 addresses
- Scans only explicitly selected TCP ports
- Configurable timeout and worker count
- JSON and CSV output
- No stealth, brute-force, exploit, or packet-crafting functionality

## Requirements
- Python 3.10+
- No third-party runtime dependencies

## Quick start
```bash
python cli.py --help
```

Example (replace with an authorized target only):
```bash
python cli.py 192.0.2.10 --ports 22,80,443 --timeout 0.5
```

192.0.2.10 is a reserved documentation address.

## Tests
```bash
python -m pip install pytest
python -m pytest -q
```

## Responsible use
Only scan systems and networks you own or have written permission to assess. Keep target ranges and ports within the approved scope.

## License
MIT. See LICENSE.