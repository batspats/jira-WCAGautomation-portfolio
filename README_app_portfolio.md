# Portfolio-Safe Flask JIRA Automation App

This Flask app demonstrates how to automate JIRA issue creation from a CSV file upload, using portfolio-safe placeholders for all sensitive information.

## Features
- Accepts CSV uploads via `/upload-csv` endpoint
- Maps CSV columns to JIRA fields (including custom fields)
- Builds JIRA issue payloads in Atlassian Document Format (ADF)
- Portfolio-safe: No credentials or real field IDs included

## Usage
1. Update placeholders in `app_portfolio.py` with your JIRA info and custom field IDs if you want to use it in production.
2. Run the app:
   ```bash
   python app_portfolio.py
   ```
3. Use Postman or curl to POST a CSV file to `http://localhost:5000/upload-csv`.

## Example CSV Columns
- Summary
- Issue Summary
- Severity
- WCAG Guideline
- User Impact
- Recommended Fix
- Reference Link
- Source Code
- Assistive Tech Tested
- Manual or Automation
- Screenshot URL
- Component
- Test URL
- Labels

## License
For portfolio and educational use. Update credentials and field IDs before production use.
