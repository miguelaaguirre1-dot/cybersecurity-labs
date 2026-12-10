# Firewall and NetFlow investigation
**Course:** CYBR 440 | **Environment:** authorized university lab

## Objective
Correlate firewall decisions, network flow statistics and centralized logs to characterize network activity.

## Tools and approach
Reviewed firewall event fields and rule logging settings, inspected Insight protocol statistics, compared application classifications in Zenarmor, and examined live flows and top talkers in ntopng. Checked Graylog forwarding configuration and searched for filterlog and NetFlowV9 records.

## Findings
- A TCP connection was blocked by the default-deny/state-violation rule. This establishes the firewall decision, not malicious intent.
- HTTP over TCP represented approximately 73% of observed traffic.
- The highest-volume IP represented approximately 50% of observed traffic.
- Firewall logs were configured for TCP forwarding to Graylog.
- TLS web activity and monitoring-related flows were observed.
- Graylog showed NetFlow activity in the message timeline, but individual records were not displayed for the selected time range.

## Interpretation
Traffic concentration can help prioritize investigation but does not establish compromise. Flow duration, throughput and application classification provide context for triage. A missing log result warrants checking time ranges and ingestion before reaching conclusions.

## Evidence
Based on original Week 3 completed lab written responses. Percentages are approximate observations from that lab, not independently remeasured. Internal addresses and screenshots omitted.
