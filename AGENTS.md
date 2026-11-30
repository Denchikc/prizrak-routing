# Repository Guidelines

## Project structure

This repository is the source of truth for Denis's Prizrak-Box routing templates. Keep all agent instructions here. `CLAUDE.md` must contain exactly `@AGENTS.md`.

Edit the public Prizrak-Box profiles in `templates/denis-adguard.template.yaml` and `templates/denis-systemdns.template.yaml`. Apply shared routing changes to both. The browser generator lives in `docs/index.html`. Consult `docs/ARCHITECTURE.md` for traffic paths and `docs/CONNECTIVITY.md` for direct probe behavior. GitHub Actions validates templates and publishes `docs/` to Pages.

Use two-space YAML indentation. Preserve rule order, group names, and `__UPPERCASE__` placeholders.

## Security

Keep public templates usable with placeholders. Substitute private values locally in the browser. Keep subscription URLs, proxy hosts and IPs, account-specific ports, credentials, tokens, UUIDs, personal DoH identifiers, and generated `*_private.yaml` files out of commits and review attachments. Never print or log secrets from generated files.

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
- System DNS mode uses the system resolver.
- DNS hijacking remains enabled in TUN templates.

## Smart/health checks
- `SMART` is the default `ENTRY`.
- Keep `ping-config` conservative on mobile data; avoid high-frequency large downloads.
- Do not reuse the same health-check URL for an always-active group if that would unintentionally inherit another group's `ping-config`.

## Development and validation

From the repository root, install PyYAML with `python -m pip install PyYAML`. After editing a template, run `python scripts/validate_templates.py` to check YAML syntax, group and rule targets, dialer targets, automatic RU exclusions, and Bybit fail-closed behavior. Check tracked files for secrets and generated private profiles.

Preview the generator with `python -m http.server 8000 --bind 127.0.0.1 --directory docs` and open `http://127.0.0.1:8000/`. The preview fetches published templates from `main`. Validate local template edits separately. For generator changes, download both variants using dummy credentials and check the resulting values.

## Commits and pull requests

Use a short, descriptive commit subject. The current initial commit establishes no prefix convention. In pull requests, identify affected profiles, explain any routing or DNS behavior change, and report validation results. For generator layout changes, use dummy data in screenshots.

## Compatibility baseline
- Prizrak-Box: 2.0.0-rc05
- Prizrak-Core: 1.19.34-r3 or newer
