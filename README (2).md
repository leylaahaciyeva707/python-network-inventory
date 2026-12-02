# Python Network Inventory Scanner

A defensive TCP inventory tool for networks you own or are explicitly authorized to assess.

## Features
- Accepts one IPv4/IPv6 address or a CIDR network
- Limits CIDR expansion to 256 addresses by default
- Checks explicitly selected TCP ports using standard connection attempts
- Configurable timeout and worker count
- Deterministic result ordering
- JSON and CSV export
- No stealth, exploitation, brute-force, or packet crafting

## Requirements
- Python 3.10+
- No runtime third-party dependencies

## Installation
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Usage
```bash
python -m net_inventory 192.0.2.10 --ports 22,80,443
python -m net_inventory 192.0.2.0/28 --ports 22,80,443 --json inventory.json
python -m net_inventory 192.0.2.10 --ports 22,80,443 --csv inventory.csv
```

On Windows, activate the environment with `.venv\\Scripts\\activate`.

## Tests
```bash
python -m pytest -q
```

## Authorization and safety
Only scan systems you own or have written permission to assess. The scanner makes ordinary TCP connection attempts and does not attempt to bypass controls or exploit services. A result marked `closed_or_filtered` cannot distinguish a closed port from one filtered by a firewall.
