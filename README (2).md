# Python Network Inventory Scanner

A small, defensive network-inventory utility for systems and networks you own or are explicitly authorized to assess. It checks a user-supplied list of TCP ports using ordinary connection attempts and reports reachable services.

## Features
- Accepts one IP address or a CIDR network
- Validates targets with Python's `ipaddress` module
- Scans only explicitly selected TCP ports
- Configurable worker count and connection timeout
- JSON and CSV export
- No stealth, exploit, brute-force, packet crafting, or vulnerability exploitation

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m net_inventory 192.0.2.10 --ports 22,80,443 --timeout 0.5
python -m net_inventory 192.0.2.0/28 --ports 22,80,443 --json inventory.json
```

## Authorization
Only scan targets you own or have written permission to assess. Keep the port list narrow and respect organizational rules. The tool limits CIDR expansion to 256 addresses by default.

## Tests
```bash
pytest -q
```
