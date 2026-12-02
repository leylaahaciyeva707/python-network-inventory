from __future__ import annotations

import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass


@dataclass(frozen=True)
class ScanResult:
    host: str
    port: int
    state: str
    service: str


def parse_targets(value: str, max_hosts: int = 256) -> list[str]:
    if max_hosts < 1:
        raise ValueError("max_hosts must be at least 1")
    try:
        if "/" in value:
            network = ipaddress.ip_network(value, strict=False)
            if network.num_addresses > max_hosts:
                raise ValueError(f"network contains more than {max_hosts} addresses")
            return [str(ip) for ip in network.hosts()]
        return [str(ipaddress.ip_address(value))]
    except ValueError as exc:
        raise ValueError(f"invalid or excessive target: {exc}") from exc


def scan_port(host: str, port: int, timeout: float = 0.5) -> ScanResult:
    if not 1 <= port <= 65535:
        raise ValueError("port must be between 1 and 65535")
    if not 0 < timeout <= 10:
        raise ValueError("timeout must be greater than 0 and no more than 10 seconds")
    try:
        with socket.create_connection((host, port), timeout=timeout):
            state = "open"
    except (OSError, TimeoutError):
        state = "closed_or_filtered"
    try:
        service = socket.getservbyport(port, "tcp")
    except OSError:
        service = "unknown"
    return ScanResult(host, port, state, service)


def scan(targets: list[str], ports: list[int], timeout: float = 0.5, workers: int = 16) -> list[ScanResult]:
    if not ports:
        raise ValueError("at least one port is required")
    if any(not 1 <= port <= 65535 for port in ports):
        raise ValueError("ports must be between 1 and 65535")
    if not 1 <= workers <= 64:
        raise ValueError("workers must be between 1 and 64")
    if not 0 < timeout <= 10:
        raise ValueError("timeout must be greater than 0 and no more than 10 seconds")
    jobs = [(host, port) for host in targets for port in ports]
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(scan_port, host, port, timeout) for host, port in jobs]
        for future in as_completed(futures):
            results.append(future.result())
    return sorted(results, key=lambda item: (ipaddress.ip_address(item.host), item.port))
