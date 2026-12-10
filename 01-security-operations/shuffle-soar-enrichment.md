# Shuffle SOAR threat intelligence workflow
**Course:** CYBR 445, Module 10

## Objective
Automate domain enrichment across multiple threat intelligence services.

## Workflow
A domain input node routes the execution argument to VirusTotal, URLScan and AlienVault OTX. Each branch returns intelligence for analyst review.

## Verified execution
The original execution screenshot dated May 17, 2026 shows overall status FINISHED, with the input node and all three enrichment nodes marked SUCCESS. The displayed start and finish times differ by six seconds.

## Interpretation
Successful workflow execution confirms that the nodes ran, not that the queried domain was malicious or that all returned intelligence was accurate. Multiple sources help analysts contextualize indicators.

## Evidence and limitations
Original Module 10 submission and independently inspected execution screenshot. The separate phishing-response workflow was a design exercise, not a functioning integration. Credentials, queried domain and private screenshot are omitted.
