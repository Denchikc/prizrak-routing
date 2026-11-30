# AGENTS.md

## Purpose
This repository is the source of truth for Denis's Prizrak-Box routing templates.

## Single instruction source
All agent instructions live in this file. `CLAUDE.md` must contain exactly `@AGENTS.md`.

## Security rules
- Never commit real subscription URLs, proxy IPs/hosts, ports tied to private accounts, usernames, passwords, tokens, UUIDs, or Personal AdGuard DoH identifiers.
- Never commit generated `*_private.yaml`.
- Never replace placeholders in `templates/*.template.yaml` with real credentials.
- Do not print or log secrets from local generated files.
- Public files must remain usable as templates without exposing private data.

## Routing invariants
- Each Prizrak profile receives only the nodes belonging to that profile/subscription via `remnawave.include-proxies`.
- Automatic groups `SMART`, `FASTEST`, `FAILOVER`, and `BYBIT_AUTO` must exclude RU nodes.
- `ENTRY` and `BYBIT_TRANSPORT` may expose all profile nodes for deliberate manual selection.
- AI services and Telegram route to `RESIDENTIAL` -> `Residential SOCKS` -> `dialer-proxy: ENTRY`.
- Bybit routes to `BYBIT_FIXED` -> `Bybit Fixed Proxy` -> `dialer-proxy: BYBIT_TRANSPORT`.
- `BYBIT_FIXED` must never contain `DIRECT`, `RESIDENTIAL`, or another final egress. Failure must be fail-closed.
- Bank/payment apps and `com.whitelistchecker` stay outside Android TUN through `tun.exclude-package`.
- RU destinations normally use `RU_DIRECT`; the configured service and network sets, including YouTube and Discord, use `BLOCKED`.
- Do not silently add a fallback that can change the final Bybit IP.

## DNS invariants
- Maintain two generated modes: Personal AdGuard DoH and System DNS.
- Personal AdGuard URL must be injected locally by the generator, never stored in Git.
- System DNS mode uses the system resolver.
- DNS hijacking remains enabled in TUN templates.

## Smart/health checks
- `SMART` is the default `ENTRY`.
- Keep `ping-config` conservative on mobile data; avoid high-frequency large downloads.
- Do not reuse the same health-check URL for an always-active group if that would unintentionally inherit another group's `ping-config`.

## Validation
After changing a template:
1. Run `python scripts/validate_templates.py`.
2. Confirm no secret-like values or generated private files are tracked.
3. Confirm all rule targets and `dialer-proxy` targets exist.
4. Confirm `BYBIT_FIXED` is fail-closed.
5. Confirm automatic groups still exclude RU.

## Compatibility baseline
- Prizrak-Box: 2.0.0-rc05
- Prizrak-Core: 1.19.34-r3 or newer
