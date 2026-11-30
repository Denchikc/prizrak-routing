# Architecture

## Normal mode

```text
App traffic
  |
  +-- Bybit ----------------> BYBIT_FIXED
  |                            -> fixed SOCKS egress
  |                            -> dialer BYBIT_TRANSPORT
  |                            -> BYBIT_AUTO / manual profile node
  |
  +-- AI + Telegram --------> RESIDENTIAL
  |                            -> residential SOCKS egress
  |                            -> dialer ENTRY
  |
  +-- selected rule sets  --> BLOCKED -> ENTRY (default)
  +-- Russian resources ----> RU_DIRECT -> DIRECT (default)
  +-- ads ------------------> ADS -> REJECT (default)
  +-- everything else ------> PROXY -> ENTRY (default)
```

`ENTRY` belongs to the currently selected Prizrak subscription profile:
- `SMART` вЂ” adaptive Prizrak-Core selection;
- `FASTEST` вЂ” latency-based `url-test`;
- `FAILOVER` вЂ” ordered failover;
- manual profile nodes.

Automatic groups exclude RU nodes. Manual selectors retain them.

## Static IP principle

The transport node may change while the final SOCKS egress remains fixed.

```text
Bybit -> Fixed SOCKS -> changing VPN transport
```

The service sees the SOCKS egress IP, not the transport node, provided the chain is operating correctly.

## Direct connectivity checks

See [Connectivity checks](CONNECTIVITY.md) for the probe endpoints and how to interpret timeouts.
