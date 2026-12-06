# Wellora requirements traceability and test plan

The implementation statuses below describe code present in this artifact. **Automated test execution and browser testing are not claimed as completed.**

| ID | Requirement | Implementation | How to verify | Expected result | Actual result |
|---|---|---|---|---|---|
| FR01 | Student account registration | Implemented | Register a new student | New account and linked pseudonymous student record | Not executed |
| FR02 | Secure login | Implemented (Django auth) | Log in valid/invalid credentials | Valid accepted; invalid rejected | Not executed |
| FR03 | Logout | Implemented | Click sign out | Session ended | Not executed |
| FR04 | Assessment form | Implemented | Open assessment | Required inputs visible | Not executed |
| FR05 | Required fields | Implemented | Omit field | Field-level error; no save | Not executed |
| FR06 | Value ranges | Implemented | Enter CGPA 15 | Rejected | Not executed |
| FR07 | Persist assessment | Implemented | Submit valid answers | Database row saved | Not executed |
| FR08 | Retrieve assessment | Implemented | Open history | Staff history; student own history | Not executed |
| FR09 | Manual behavioural indicators | Implemented | Complete form | Model-supported features accepted | Not executed |
| FR10 | CSV import | Implemented | Upload valid/invalid CSV | All rows validated; invalid batch rejected | Not executed |
| FR11 | Model input transformation | Implemented | Submit valid form | Model feature frame built | Not executed |
| FR12 | Risk signal | Implemented | Submit valid form | Low/moderate/elevated output | Not executed |
| FR13 | Staff output | Implemented | Open result as staff | Risk and interpretation shown | Not executed |
| FR14 | Success confirmation | Implemented | Submit valid form | Success message | Not executed |
| FR15 | Safe validation errors | Implemented for form/import | Enter bad data | No traceback or private values | Not executed |
| FR16 | Student own-record access | Implemented for student portal | Student A tries staff endpoints | Access denied | Not executed |
| FR17 | No sensitive data in URLs/messages/logs | Partially implemented | Inspect URL, browser errors, logs, reverse proxy | No sensitive content | Requires deployment audit |
| FR18 | Human interpretation disclaimer | Implemented | View staff result | Non-diagnostic notice | Not executed |
| FR19 | Follow-up records | Implemented | Save alert review | Follow-up stored | Not executed |
| FR21 | Student views own explained early-warning indicator | Implemented in code; pending runtime verification | Submit as student and open result | Own qualitative category, explanation, support options; other students denied | Not executed |
| FR22 | Provide student support guidance | Implemented in code; pending runtime verification | Open support page | General guidance and urgent-help signposting without fabricated local contact details | Not executed |
| FR20 | Document expected and actual tests | Partially implemented | Run test suite and record browser tests | Results documented | Automated test files included; not executed |

## Security and scope
- Self-registration creates **STUDENT** accounts only. Authorised staff accounts must be provisioned by an administrator using Django admin and a STAFF profile role.
- Students may securely view their own qualitative risk category, explanation, non-diagnostic disclaimer and support guidance. Staff may review indicators under their authorised role. Students cannot access each other’s records.
- Existing pseudonymised staff-created student records are not automatically linked to newly registered accounts.
- CSV import is staff-only, uses exact column matching and whole-batch validation, and refuses to overwrite registered student records.
- Current model supports the fields listed in the form; attendance, assignment submission and other university-system indicators are **not** included in the trained model.
- Clinical/regional validation, institutional approval, comprehensive security testing, and a full production deployment audit remain **future work**.

## Run tests
`python manage.py test accounts assessments`

## Manual test log template
| Test ID | Tester | Date | Input/action | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|---|---|
| TC01 | | | Register student | Account created, student code linked | | | |
| TC02 | | | Student attempts /students/ | Denied | | | |
| TC03 | | | Valid assessment submission | Confirmation and saved record | | | |
| TC04 | | | CGPA 15 | Field validation error | | | |
| TC05 | | | Valid CSV import | Saved rows | | | |
| TC06 | | | Invalid CSV row | No rows saved | | | |
| TC07 | | | Inspect URL and logs | No private student details | | | |

## Student results — additional manual test cases
| Test ID | Tester | Date | Input/action | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|---|---|
| TC08 | | | Student A submits a valid assessment | Saved, success message, redirects to own interpreted result | | | |
| TC09 | | | Student B opens Student A's result URL | 404, no data disclosure | | | |
| TC10 | | | Student A opens own history | Own results only; result links available | | | |
| TC11 | | | Open support page | Safe guidance, no unsupported contacts | | | |
| TC12 | | | Review own result | Qualitative indicator, limitations, no numerical depression probability | | | |

**Governance:** Student-facing risk categories should be enabled for real institutional use only after appropriate ethical/institutional approval, human support arrangements and regional validation. This demonstration does not provide clinical assessment or emergency response.
