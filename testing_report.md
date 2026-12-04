# CyberShield Testing Report

**Student:** Lakshana S  
**Project:** CyberShield – Security Log Analyzer  
**Testing environment:** Windows laptop, Python 3, Flask (fill in exact versions after testing)

## Test cases
| ID | Test | Expected result | Actual result | Status |
|---|---|---|---|---|
| T01 | Open local dashboard | Dashboard loads | Fill after running | Pending |
| T02 | Load included sample logs | Events and repeated-IP alerts appear | Fill after running | Pending |
| T03 | Upload valid TXT file | File is analyzed and table updates | Fill after running | Pending |
| T04 | Upload valid CSV-style text | File is analyzed | Fill after running | Pending |
| T05 | Upload unsupported extension | Validation error shown | Fill after running | Pending |
| T06 | Upload no file | Validation message shown | Fill after running | Pending |
| T07 | Three failed attempts from one IP | Medium alert appears | Fill after running | Pending |
| T08 | Ten failed attempts from one IP | High alert appears | Fill after running | Pending |
| T09 | Upload file larger than 2 MB | Request rejected | Fill after running | Pending |
| T10 | Log line includes HTML-like text | Text displayed safely, not executed | Fill after running | Pending |

## Results summary
Complete this section only after executing each test. Include screenshots of the working dashboard and selected tests.

## Conclusion
The prototype is intended to demonstrate basic defensive log review and rule-based detection. Record any bugs, false positives, and improvements observed during testing.
