#!/usr/bin/env python3
from pathlib import Path
import json
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    ROOT / "templates" / "denis-adguard.template.yaml",
    ROOT / "templates" / "denis-systemdns.template.yaml",
]
BUILTINS = {"DIRECT", "REJECT", "REJECT-DROP", "PASS", "COMPATIBLE"}

def fail(msg):
    print("ERROR:", msg)
    sys.exit(1)

for path in FILES:
    text = path.read_text(encoding="utf-8")
    try:
        cfg = yaml.safe_load(text)
    except Exception as e:
        fail(f"{path.name}: YAML parse failed: {e}")

    groups = {g["name"]: g for g in cfg.get("proxy-groups", [])}
    proxies = {p["name"]: p for p in cfg.get("proxies", [])}
    providers = set((cfg.get("rule-providers") or {}).keys())

    required = {
        "SMART","FASTEST","FAILOVER","ENTRY","RESIDENTIAL",
        "BYBIT_AUTO","BYBIT_TRANSPORT","BYBIT_FIXED",
        "BLOCKED","RU_DIRECT","ADS","PROXY",
        "WL_RU_DIRECT","WL_GLOBAL_DIRECT",
    }
    missing = required - set(groups)
    if missing:
        fail(f"{path.name}: missing groups {sorted(missing)}")

    for name in ("SMART","FASTEST","FAILOVER","BYBIT_AUTO"):
        ex = groups[name].get("exclude-filter", "")
        if "russia" not in ex.lower() or "росси" not in ex.lower():
            fail(f"{path.name}: {name} does not visibly exclude RU")
        if groups[name].get("empty-fallback") != "REJECT":
            fail(f"{path.name}: {name} is not fail-closed when empty")

    byfixed = groups["BYBIT_FIXED"].get("proxies", [])
    if byfixed != ["Bybit Fixed Proxy"]:
        fail(f"{path.name}: BYBIT_FIXED must contain only the fixed proxy")

    if proxies["Residential SOCKS"].get("dialer-proxy") != "ENTRY":
        fail(f"{path.name}: Residential dialer must be ENTRY")
    if proxies["Bybit Fixed Proxy"].get("dialer-proxy") != "BYBIT_TRANSPORT":
        fail(f"{path.name}: Bybit dialer must be BYBIT_TRANSPORT")

    targets = set(groups) | set(proxies) | BUILTINS
    for rule in cfg.get("rules", []):
        if not isinstance(rule, str):
            fail(f"{path.name}: non-string rule {rule!r}")
        parts = rule.split(",")
        if len(parts) < 2:
            fail(f"{path.name}: malformed rule {rule}")
        target = parts[-1]
        if target in {"no-resolve", "src"} and len(parts) >= 3:
            target = parts[-2]
        if target not in targets:
            fail(f"{path.name}: unknown rule target {target!r} in {rule!r}")
        if parts[0] == "RULE-SET" and len(parts) >= 3 and parts[1] not in providers:
            fail(f"{path.name}: missing rule-provider {parts[1]!r}")

    required_tokens = [
        "__RES_SERVER_YAML__", "__RES_PORT__", "__RES_USERNAME_YAML__",
        "__RES_PASSWORD_YAML__", "__BYBIT_SERVER_YAML__", "__BYBIT_PORT__",
        "__BYBIT_USERNAME_YAML__", "__BYBIT_PASSWORD_YAML__",
    ]
    for token in required_tokens:
        if token not in text:
            fail(f"{path.name}: missing placeholder {token}")

    if path.name.startswith("denis-adguard") and "__ADGUARD_DOH_YAML__" not in text:
        fail(f"{path.name}: missing AdGuard placeholder")

print("OK: templates validated")
