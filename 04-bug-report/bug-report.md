
# Bug Report

## 1. Introduction
This document records defects and potential defects discovered during functional testing of Gapura App.

## 2. Bug Reports

### BUG-001: Google Maps Field Accepts Non-URL Input

**Bug ID:** BUG-001

**Title:** Google Maps field accepts and saves input that is not a URL.

**Related Test Case:** TC-OWN-007

**Environment:**
- Operating System: Windows
- Browser: Google Chrome
- Browser Version: To be confirmed
- Testing Date: 04 December 2026

**Preconditions:**
- Tester has logged in to the Gapura App.
- Tester has opened the Edit Profile form.

**Steps to Reproduce:**
1. Open the Edit Profile form.
2. Enter `Alamat Uji QA, Jakarta` in the Google Maps field.
3. Click the Save Changes button.
4. Reopen the Edit Profile form.
5. Check the Google Maps field.

**Expected Result:**
If the field is intended to accept a Google Maps URL, the system should validate the input format and reject values that are not valid URLs.

**Actual Result:**
The system accepts the text `Alamat Uji QA, Jakarta` and saves it successfully. The same text remains in the field after reopening the Edit Profile form.

**Severity:** To be assessed after requirement confirmation.

**Priority:** To be assessed after requirement confirmation.

**Status:** Open - Pending Confirmation

**Evidence:**
- TC-OWN-007_manual_05.png
- TC-OWN-007_manual_07.png

---

### BUG-002: Shopee Link Is Not Saved After Profile Update

**Bug ID:** BUG-002

**Title:** Shopee link field does not retain the entered URL after saving the profile.

**Related Test Case:** TC-OWN-007

**Environment:**
- Operating System: Windows
- Browser: Google Chrome
- Browser Version: To be confirmed
- Testing Date: 04 December 2026

**Preconditions:**
- Tester has logged in to the Gapura App.
- Tester has opened the Edit Profile form.

**Steps to Reproduce:**
1. Open the Edit Profile form.
2. Enter `uji_qa` in the Shopee field and save the profile.
3. Reopen the Edit Profile form and check the Shopee field.
4. Enter the valid URL `https://shopee.co.id/` in the Shopee field.
5. Save the profile again.
6. Reopen the Edit Profile form and check the Shopee field.

**Expected Result:**
The system should save the valid Shopee URL and display the same URL when the Edit Profile form is reopened.

**Actual Result:**
The application displays a success notification after saving. However, the Shopee field is empty when the Edit Profile form is reopened. This behavior also occurs when a valid URL (`https://shopee.co.id/`) is entered.

**Severity:** Medium (provisional).

**Priority:** Medium (provisional).

**Status:** Open

**Evidence:**
Evidence of the Shopee field before saving, after the success notification, and after reopening the Edit Profile form. Evidence filenames will be added after verification.

---

## 3. Notes

1. BUG-001 requires confirmation of the official requirement for the Google Maps field before it can be classified as a confirmed defect.
2. BUG-002 requires further investigation to determine why the Shopee URL is not retained after saving.
3. The findings documented here do not automatically change the test execution status of TC-OWN-007.
4. TC-OWN-007 remains recorded as Pass in the current test result document.
5. Severity and priority values are provisional and may be revised after further investigation.
