# Security

MoonlightHK is experimental; no stable supported version or guaranteed
response timeframe is established.

For vulnerabilities, use GitHub private vulnerability reporting if enabled.
Otherwise open a minimal issue requesting a private reporting channel without
publishing vulnerability details, credentials, pairing private keys, tokens,
host addresses, or full logs. Contact the maintainer through the repository.

The 0.5.0 Windows installer is unsigned. HTTPS and matching SHA-256 verify
integrity against the GitHub release metadata; they do not independently
authenticate the publisher. Never bypass safety warnings automatically.
If signing is added, use restricted secrets in reviewed release-only jobs;
never commit signing keys or passwords to Git or embed them in artifacts.
Pairing credentials stay local. Clipboard sharing is opt-in; avoid sharing
sensitive text with the host.
