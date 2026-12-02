import pytest
from net_inventory.scanner import parse_targets, scan_port

def test_single_ip():
    assert parse_targets("192.0.2.5") == ["192.0.2.5"]

def test_cidr_is_bounded():
    assert parse_targets("192.0.2.0/30") == ["192.0.2.1", "192.0.2.2"]
    with pytest.raises(ValueError):
        parse_targets("10.0.0.0/8")

def test_invalid_target():
    with pytest.raises(ValueError):
        parse_targets("not-an-ip")

def test_port_validation():
    with pytest.raises(ValueError):
        scan_port("127.0.0.1", 70000)
