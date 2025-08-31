# JIRA Automation Portfolio Project

This project demonstrates how to automate the creation of JIRA issues from a CSV file using Python. All sensitive information and custom field IDs have been replaced with placeholders for safe sharing.

## Features
- Reads WCAG accessibility audit issues from a CSV file
- Maps CSV columns to JIRA fields (including custom fields)
- Builds JIRA issue payloads in Atlassian Document Format (ADF)
- (Optional) Sends issues to JIRA via REST API
- Portfolio-safe: No credentials or real field IDs included

## How It Works
1. Configure your JIRA credentials and custom field IDs in `push_issues_portfolio.py` (replace placeholders with your values)
2. Prepare your CSV file with the required columns
3. Run the script to generate JIRA issue payloads
4. (Optional) Uncomment the API request code to create issues in JIRA

## Usage
```bash
python push_issues_portfolio.py
```

## CSV Format Example
| Summary | Issue Summary | Severity | WCAG Guideline | User Impact | Recommended Fix | Reference Link | Source Code | Assistive Tech Tested | Manual or Automation | Screenshot URL | Component | Test URL | Labels |
|---------|--------------|----------|----------------|-------------|-----------------|---------------|-------------|----------------------|----------------------|----------------|-----------|----------|--------|
| ...     | ...          | ...      | ...            | ...         | ...             | ...           | ...         | ...                  | ...                  | ...            | ...       | ...      | ...    |

## Custom Field Placeholders
Replace the following placeholders with your actual JIRA custom field IDs:
- `customfield_SEVERITY`
- `customfield_WCAG_GUIDELINE`
- `customfield_USER_IMPACT`
- `customfield_RECOMMENDED_FIX`
- `customfield_REFERENCE_LINK`
- `customfield_SOURCE_CODE`
- `customfield_ASSISTIVE_TECH`
- `customfield_TEST_METHODS`
- `customfield_SCREENSHOT_URL`
- `customfield_COMPONENT`
- `customfield_TEST_URL`

## License
This project is provided for portfolio and educational purposes. Please update credentials and field IDs before using in production.
![Jira_Automation](https://github.com/user-attachments/assets/8a92ba14-b144-43c4-b706-af9e2179794b)

