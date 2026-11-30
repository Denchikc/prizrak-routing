# Security

This repository is intentionally public-safe.

Do **not** commit:
- subscription URLs;
- SOCKS/VPN server addresses used by private accounts;
- usernames/passwords;
- Personal AdGuard DoH URLs/IDs;
- generated `*_private.yaml`;
- application backups containing credentials.

## Web generator

`docs/index.html` fetches only the public template files from this repository.
The values typed into the form are substituted locally in browser memory and are
used only to build the downloaded private YAML. The generator contains no code
that uploads form fields.

Do not add analytics, external form handlers or remote logging to the generator.

## If a secret is committed accidentally

1. rotate/revoke it immediately;
2. remove it from the current tree;
3. rewrite Git history if the repository was public;
4. issue new proxy/subscription credentials.
