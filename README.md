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

Claude refreshes the report every hour and commits the new `data.json` here, so the commit history works as an archive of past briefs. Once a day, at 06:00 CET, it runs a full scan of all sources (CISA KEV, MSRC, vendor advisories, security news, research blogs and team-added sources). The other hourly runs are quick incremental updates: new KEV entries, Microsoft advisories and the latest news. The page checks for new data every 5 minutes and reloads itself.

All summaries are paraphrased, and CVSS scores and counts are as reported by the cited sources. Confirm details against vendor advisories before approving changes.
