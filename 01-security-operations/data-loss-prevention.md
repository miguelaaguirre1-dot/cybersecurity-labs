# Sensitive data detection and DLP
**Course:** CYBR 445, Module 4

## Approach
Examined regular-expression matching, Google DLP demo classifications and Google Vision OCR results in an authorized exercise.

## Recorded findings
The submission contains a named-group expression for matching names and email addresses. DLP identified categories including phone numbers, email addresses, payment card numbers, healthcare identifiers and government identifiers. OCR was reported to recover most text from the sample image.

## Lessons
Pattern matching alone is insufficient for context-dependent identifiers. Validation, contextual classifiers and OCR can complement regex. False positives and false negatives require testing against representative data.

## Evidence and limitations
Original written lab answers. No quantitative accuracy, successful custom OCR script execution or production deployment is claimed. No sensitive sample data is reproduced.
