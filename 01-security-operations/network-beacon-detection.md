# Network beacon detection with Suricata, Zeek and RITA
**Course:** CYBR 445, Module 5 | Authorized lab

## Investigation
I reviewed Suricata alerts in Elasticsearch, documented a custom content-matching IDS rule, inspected a 17-packet capture in Wireshark, and compared Zeek connection, DNS, HTTP, file and TLS logs with RITA analytics.

## What I found
- Repeated DNS TXT traffic warranted investigation.
- RITA reported a candidate beacon with 20,054 connections and a beacon score of 0.989 (scale 0–1).
- A candidate DNS tunneling domain had 62,468 unique records, only two more than the next domain.
- A PowerShell user-agent string and connections exceeding 1,000 seconds were additional triage leads.

## What these findings mean
Beacon scores, DNS volume and scripting user agents are signals, not proof of compromise. Correlate with endpoint evidence and legitimate service baselines before escalation. The small packet capture and RITA aggregate results are separate observations.

## Evidence
I based this write-up on my original Module 5 submission. Rule-trigger screenshots and raw captures were not independently inspected. Domain names omitted to avoid implying current maliciousness.
