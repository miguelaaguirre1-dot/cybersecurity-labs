# Autopsy: Data leakage forensic investigation
**Course:** CYBR 440 | **Dataset:** NIST CFReDS data leakage case

## Objective
I used a preprocessed Windows forensic image to look for evidence relevant to suspected insider data leakage.

## Approach
In Autopsy, I reviewed browser history, registry artifacts, email communications, operating system accounts, downloaded files, program execution records and USB attachment artifacts.

## Findings recorded in the submission
| Artifact category | Observation |
| --- | --- |
| Browser history | iCloud access |
| Registry | Eastern Standard Time configuration |
| Cloud software | Google and Apple clients downloaded; Google Drive Sync executed |
| Email | Communications consistent with a suspected attempt to obtain business data |
| Cleanup utilities | Eraser and CCleaner downloads |
| Program execution | CCleaner execution recorded on March 25, 2015 |
| Removable media | Two SanDisk Cruzer Fit devices reported |

## Assessment
Cloud synchronization, removable media and cleanup utilities provide investigative leads. Their presence alone does not prove that a specific file was exfiltrated. Registry time-zone settings and artifact timestamps must be reconciled before constructing a timeline.

## Evidence and limitations
I based this write-up on my original Module 7 answers. The image was already processed for the exercise; acquisition and independent image validation were not performed as part of this documented work. Original screenshots have not been reviewed.

Public dataset reference: https://cfreds-archive.nist.gov/data_leakage_case/data-leakage-case.html
