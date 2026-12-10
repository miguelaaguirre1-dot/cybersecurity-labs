# Threat intelligence enrichment using APIs
**Course:** CYBR 445 | **Environment:** authorized university lab

## Objective
Retrieve and interpret structured threat intelligence from multiple services.

## Approach and results
- VirusTotal: reviewed antivirus-engine classifications for a supplied sample. Bitdefender returned Gen:Variant.Trojan.TrickBot.1; another engine returned an undetected result.
- URLScan: submitted example.com and examined returned JSON, including the HTTP GET request, document URL and request metadata.
- AlienVault OTX: examined an IPv4 indicator response containing 16 associated pulses and a reputation field of 0. Reviewed the available intelligence categories.
- Python: documented a requests-based OTX query using an authentication header.

## Interpretation
Vendor verdicts can differ. Pulse counts and reputation fields require context and are not proof of maliciousness. Structured JSON supports repeatable enrichment workflows.

## Limitations
STIX/TAXII collection discovery and retrieval were not completed because of lab network connectivity problems. No collection count or successful retrieval is asserted.

## Credential handling
Original API credentials are excluded. For future implementations, load keys from environment variables or a secret manager and never commit them to source control.

## Evidence
Based on original Module 3 lab answers and recorded JSON responses. No live API calls were performed for this write-up.
