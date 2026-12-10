# Cyber deception and honeypot analysis
**Course:** CYBR 445 | **Environment:** authorized university lab

## Objective
I explored how deception tools could help detect suspicious activity early and collect information about attacker behavior.

## Documented observations
My lab submission records 32 available Canarytokens types at the time of the exercise. I also reported receiving a notification shortly after opening a Word decoy document.

## Tools evaluated
| Tool | Defensive purpose |
| --- | --- |
| Canarytokens | Alert on interaction with a decoy resource |
| Portspoof | Introduce misleading reconnaissance responses |
| Cowrie | Record activity in a simulated SSH environment |
| Spidertrap | Generate misleading web paths for automated scanners |

## Lessons
Decoys can provide high-signal alerts when legitimate interaction is unlikely. Honeypot telemetry can inform detection engineering. Deception should be isolated, authorized and monitored.

## Evidence and limitations
I based this write-up on my original Week 2 answers. The notification is reported by the submission; embedded screenshots, scan output and honeypot logs have not been independently inspected. No claim of a successful real-world attacker detection is made.
