<div align="center">

# 🌐 Python Network Inventory

**A scoped TCP inventory utility for systems and networks you own or are authorized to assess.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Network Security](https://img.shields.io/badge/Focus-Network%20Inventory-167D5A)](#)
[![CI](https://github.com/leylaahaciyeva707/python-network-inventory/actions/workflows/tests.yml/badge.svg)](https://github.com/leylaahaciyeva707/python-network-inventory/actions/workflows/tests.yml)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

</div>

---

## Overview

Python Network Inventory performs straightforward TCP connection checks against a single IP address or a limited CIDR range. It records whether each selected TCP port accepted a connection and exports the results in JSON or CSV format.

The project demonstrates practical networking concepts, Python socket programming, input validation, concurrency, and safe scoping.

> Use this utility only on systems you own or have explicit permission to assess. A TCP connection check is not a vulnerability scan and does not identify or exploit security weaknesses.

## Features

- Accepts one IPv4/IPv6 address or a CIDR network
- Limits CIDR expansion to 256 addresses
- Checks only explicitly selected TCP ports
- Configurable connection timeout and worker count
- Concurrent checks with deterministic output ordering
- JSON and CSV report export
- Standard-library runtime; no third-party dependencies
- Automated tests and GitHub Actions CI

## Requirements

- Python 3.10+
- No runtime third-party dependencies
- Network permission for the target systems

## Installation

```bash
git clone https://github.com/leylaahaciyeva707/python-network-inventory.git
cd python-network-inventory

python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Usage

Show all options:

```bash
python -m net_inventory --help
```

Check selected ports on one address:

```bash
python -m net_inventory 192.0.2.10 --ports 22,80,443
```

Check a small documentation network:

```bash
python -m net_inventory 192.0.2.0/28 --ports 22,80,443
```

Set timeout and worker count:

```bash
python -m net_inventory 192.0.2.10 --ports 22,80,443 --timeout 1 --workers 8
```

Export results:

```bash
python -m net_inventory 192.0.2.10 --ports 22,80,443 --json inventory.json
python -m net_inventory 192.0.2.10 --ports 22,80,443 --csv inventory.csv
```

After installation, the `net-inventory` command is also available.

## Result states

| State | Meaning |
|---|---|
| `open` | The TCP connection was accepted |
| `closed_or_filtered` | The connection failed or timed out; the tool cannot distinguish a closed port from firewall filtering |

The service name is resolved from the local system's TCP service database. It is a conventional service label, not verified application identification.

## How it works

1. Parse and validate the supplied IP address or CIDR network.
2. Enforce the 256-address CIDR limit.
3. Validate the selected TCP ports, timeout, and worker count.
4. Attempt ordinary TCP connections to each host/port pair.
5. Collect results concurrently and sort them deterministically.
6. Print the inventory and optionally export JSON and/or CSV.

## Tests

Run the automated tests:

```bash
python -m pytest -q
```

GitHub Actions tests the package on Python 3.10, 3.11, 3.12, and 3.13. See the [latest workflow results](https://github.com/leylaahaciyeva707/python-network-inventory/actions).

## Project structure

```text
python-network-inventory/
├── .github/
│   └── workflows/
│       └── tests.yml
├── net_inventory/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   └── scanner.py
├── tests/
│   └── test_scanner.py
├── pyproject.toml
├── LICENSE
└── README.md
```

## Scope and limitations

- Uses ordinary TCP connection attempts; it does not perform raw-packet scanning.
- Does not identify software versions, vulnerabilities, or operating systems.
- Does not attempt stealth, exploitation, brute force, or authentication.
- A failed connection is reported as `closed_or_filtered`; filtering and a closed port cannot be distinguished.
- The default maximum CIDR size is 256 addresses.
- Scans should be kept within written authorization and an agreed scope.

## Responsible use

Only scan assets you own or have explicit written permission to assess. Confirm the target range and allowed ports before running the tool. Avoid scanning public or third-party networks without authorization.

## Skills demonstrated

`Python` · `TCP/IP` · `Socket Programming` · `IP Addressing` · `CIDR` · `Concurrency` · `CLI Design` · `JSON` · `CSV` · `pytest` · `GitHub Actions`

## Author

**Leyla Hacıyeva** — Computer Science student interested in cybersecurity, networking, and Blue Team operations.

- GitHub: [@leylaahaciyeva707](https://github.com/leylaahaciyeva707)

---

<div align="center">

*Inventory with permission. Document with clarity.*

</div>
