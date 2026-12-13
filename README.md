# Daily cyber threat brief

A daily threat intelligence brief for a Microsoft 365 / Entra / Defender security team. It ranks newly exploited vulnerabilities and vendor patches into a patch queue, shows a timeline of exploitation events and CISA KEV deadlines, and aggregates news from Polish outlets, vendor research teams and major security news sites.

**Live page:** https://teamsgod.github.io/cyber-threat-brief/

## What's in the report

- **Patch queue**: P0 (act today), P1 (this week) and P2 (next window), each with a CVSS score, exploitation status, recommended action, a short risk description and links to sources.
- **Timeline**: exploitation events, vendor fixes and KEV deadlines from the last week, each with its risk and sources.
- **Microsoft section**: Patch Tuesday, out-of-band fixes and known update issues.
- **Threat landscape and news feed**: about 30 sources, filterable by group (Poland, Research, News), source or keyword.
- **Hunt and harden**: practical steps for Defender XDR, Entra and Exchange admins.

## How it's updated

Claude generates the report every morning at 06:38 CET from public sources (CISA KEV, MSRC, vendor advisories, security news and research blogs) and commits a new `index.html` here, so the commit history works as an archive of past briefs.

All summaries are paraphrased, and CVSS scores and counts are as reported by the cited sources. Confirm details against vendor advisories before approving changes.
