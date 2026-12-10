# Boss of the SOC: Web intrusion investigation

## Context
Bellevue University academic investigation, February 2026. This was a simulated security incident analyzed in Splunk, not a production incident.

## Objective
Identify suspicious web activity, the affected system and evidence of attempted compromise.

## Recovered findings
| Artifact | Finding |
| --- | --- |
| Suspicious source IP in lab dataset | 40.80.148.42 |
| Target host in lab dataset | 192.168.250.70 |
| Scanner identified | Acunetix |
| Web application | Joomla |

The investigation also examined brute-force activity. During follow-up analysis, Suricata telemetry was used to investigate a suspicious executable. Searches in Sysmon for the filename and hash returned no results, illustrating that an absent result in one telemetry source does not establish absence of activity.

## Analytical takeaways
- Correlate network and endpoint telemetry before drawing conclusions.
- Distinguish observed scanning and authentication attempts from confirmed compromise.
- Validate file artifacts against the underlying events rather than relying on an initial hypothesis.

## Evidence status
Reconstructed from contemporaneous lab discussion. Original screenshots, exact SPL queries, event timestamps and full incident timeline are not currently available. No claim of containment or remediation is made. Dataset indicators are historical exercise artifacts, not current threat intelligence.
