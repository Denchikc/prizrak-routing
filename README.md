# prizrak-routing

Configure Prizrak-Box routing per app and service. Choose a DNS mode for your privacy needs and assign a dedicated SOCKS exit to services that require a stable IP.

## Web generator

Open the published generator:

**https://denchikc.github.io/prizrak-routing/**

It downloads only the public templates from this repository. Proxy endpoints,
usernames, passwords and the Personal AdGuard DoH URL are substituted locally
in the browser and are not sent back to GitHub by the generator.

## What this config does

- one routing template can be used with different Prizrak subscription profiles;
- `SMART`, `FASTEST`, `FAILOVER` use only nodes of the active profile;
- automatic selection excludes RU-labelled nodes, while manual selectors retain them;
- AI services + Telegram use a dedicated residential SOCKS exit;
- Bybit uses a separate fixed SOCKS exit and fails closed if that exit is unavailable;
- bank/payment apps use the Android network directly;
- traffic matching the configured domain and network sets, including YouTube and Discord, is routed through VPN by default;
- ordinary RU traffic is direct by default;
- Personal AdGuard and System DNS variants are generated separately;
- [direct connectivity checks](docs/CONNECTIVITY.md) show which test endpoints respond.

The design borrows useful ideas from RU-Bundle by Legiz and Ultimate by Davoyan
(TUN/DNS structure, fake-IP exclusions, rule-provider layout), but keeps a much
smaller TUN exclusion list and adds Prizrak-Core `smart`, `ping-config`,
`fallback-urls`, residential chaining and a fixed-IP Bybit path.

## Compatibility

Baseline used for this repository:
- Prizrak-Box `2.0.0-rc05`
- Prizrak-Core `1.19.34-r3` or newer

## Important: public templates are not ready-to-import private configs

`templates/*.template.yaml` intentionally contain placeholders. Never put real
credentials in Git.

The browser generator is published through GitHub Pages from `docs/index.html`.
It downloads the current public template from this repository, then performs all
secret substitutions locally in the browser. Proxy credentials and Personal
AdGuard DoH are not sent back to GitHub or any other service by the generator.

Fill:

Residential SOCKS (4 fields):
1. host/IP
2. port
3. username
4. password

Bybit Fixed SOCKS (4 fields):
5. host/IP
6. port
7. username
8. password

The AdGuard variant also asks separately for the Personal AdGuard DoH URL.

The browser produces:
- `Prizrak_Denis_AdGuard_private.yaml`
- `Prizrak_Denis_SystemDNS_private.yaml`

Import those private files into Prizrak-Box. Do not commit them.

## Updating

The public YAML templates are the source of truth. After a template change:
1. GitHub Actions validates the public YAML;
2. GitHub Pages redeploys the generator when `docs/` changes;
3. open the web generator;
4. generate fresh private YAML;
5. re-import it into Prizrak-Box.

The generator always fetches the latest `main` template, so it does not need to
be manually updated when only routing YAML changes.

## Validation

```bash
python scripts/validate_templates.py
```

The validator checks YAML syntax, required groups, rule targets, chain targets,
RU exclusion on automatic groups and the Bybit fail-closed invariant.

## Security

See `SECURITY.md`. Generated `*_private.yaml`, subscription URLs, private
proxy endpoints and credentials must never be committed.
