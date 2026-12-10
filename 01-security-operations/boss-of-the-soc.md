# Boss of the SOC: Web intrusion investigation

## Context
In February 2026, I investigated a simulated security incident in Splunk as part of my Bellevue University coursework.

## Objective
I wanted to identify suspicious web activity, determine which system was targeted and look for evidence of attempted compromise.

## Recovered findings
| Artifact | Finding |
| --- | --- |
| Suspicious source IP in lab dataset | 40.80.148.42 |
| Target host in lab dataset | 192.168.250.70 |
| Scanner identified | Acunetix |
| Web application | Joomla |

I also examined brute-force activity and used Suricata telemetry to investigate a suspicious executable. When I searched Sysmon for the filename and hash, I found no results. That illustrates why a missing result in one log source doesn't establish that the activity never occurred.

## Analytical takeaways
- Correlate network and endpoint telemetry before drawing conclusions.
- Distinguish observed scanning and authentication attempts from confirmed compromise.
- Validate file artifacts against the underlying events rather than relying on an initial hypothesis.

## Evidence status
I reconstructed this write-up from my original lab discussion. Original screenshots, exact SPL queries, event timestamps and full incident timeline are not currently available. No claim of containment or remediation is made. Dataset indicators are historical exercise artifacts, not current threat intelligence.
