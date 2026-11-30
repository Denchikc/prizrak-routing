# Direct connectivity checks

`WL_RU_DIRECT` tests https://ya.ru and `WL_GLOBAL_DIRECT` tests https://www.gstatic.com/generate_204. Both probes use the direct route.

A successful check confirms that its endpoint responded. A timeout on one or both probes can have several causes, including DNS resolution, a captive portal, or an endpoint outage. Compare the results with a direct cellular check when diagnosing connectivity.

The Android cellular checker runs outside the TUN interface. If the personal DoH resolver is unavailable, the System DNS template uses the system resolver.
