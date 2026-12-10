# Shuffle SOAR threat intelligence workflow
**Course:** CYBR 445, Module 10

## Objective
I wanted to check a domain against several threat intelligence services without having to query each one individually.

## Workflow
I built a workflow where a domain input node routes the execution argument to VirusTotal, URLScan and AlienVault OTX. Each branch returns intelligence for analyst review.

## Verified execution
My original execution screenshot dated May 17, 2026 shows overall status FINISHED, with the input node and all three enrichment nodes marked SUCCESS. The displayed start and finish times differ by six seconds.

## Interpretation
Successful workflow execution confirms that the nodes ran, not that the queried domain was malicious or that all returned intelligence was accurate. Multiple sources help analysts contextualize indicators.

## Evidence and limitations
This write-up draws on my original Module 10 submission and an independently inspected execution screenshot. The separate phishing-response workflow was a design exercise, not a functioning integration. Credentials, queried domain and private screenshot are omitted.
