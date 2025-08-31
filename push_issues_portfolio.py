import requests
import base64
import csv
import json
import os

# Jira setup (portfolio-safe)
JIRA_BASE_URL = "https://your-domain.atlassian.net"
JIRA_EMAIL = "your-email@example.com"
JIRA_API_TOKEN = "YOUR_API_TOKEN"
JIRA_PROJECT_KEY = "YOUR_PROJECT_KEY"

# Auth header using basic auth
auth_string = f"{JIRA_EMAIL}:{JIRA_API_TOKEN}"
auth_header = {
    "Authorization": f"Basic {base64.b64encode(auth_string.encode()).decode()}",
    "Content-Type": "application/json"
}

# Valid dropdown options
VALID_SEVERITY = ["Critical", "Severe", "Serious", "Minor"]
VALID_TEST_METHODS = ["Manual", "Automation", "Hybrid"]

# Text sanitization
def sanitize_text(text):
    return text.replace("\n", " ").strip()

# ADF paragraph wrapper
def adf_paragraph(text):
    return {
        "type": "doc",
        "version": 1,
        "content": [
            {
                "type": "paragraph",
                "content": [{"type": "text", "text": sanitize_text(text)}]
            }
        ]
    }

# Maps severity to Jira priority ID
def map_severity_to_priority_id(severity):
    priority_map = {
        "Critical": "1",  # Highest
        "Severe": "2",
        "Serious": "3",
        "Minor": "4"      # Lowest
    }
    return priority_map.get(severity, "3")  # Default to Serious

# Maps severity to custom field ID (placeholder)
def map_severity_to_customfield_id(severity):
    severity_map = {
        "Critical": "CUSTOMFIELD_ID_CRITICAL",
        "Severe": "CUSTOMFIELD_ID_SEVERE",
        "Serious": "CUSTOMFIELD_ID_SERIOUS",
        "Minor": "CUSTOMFIELD_ID_MINOR"
    }
    return severity_map.get(severity, "CUSTOMFIELD_ID_MINOR")  # Default to Minor

# Transform CSV row
def transform_row(row):
    return {
        "summary": sanitize_text(row.get("Summary", "")),
        "description": row.get("Issue Summary", ""),
        "severity": row.get("Severity", ""),
        "wcag_guideline": row.get("WCAG Guideline", ""),
        "user_impact": row.get("User Impact", ""),
        "recommended_fix": row.get("Recommended Fix", ""),
        "reference_link": row.get("Reference Link", ""),
        "source_code": row.get("Source Code", ""),
        "assistive_tech": row.get("Assistive Tech Tested", ""),
        "test_method": row.get("Manual or Automation", ""),
        "screenshot_url": row.get("Screenshot URL", ""),
        "component": row.get("Component", ""),
        "test_url": row.get("Test URL", ""),
        "labels": row.get("Labels", "").split(",")
    }

# Build Jira issue payload
def create_jira_issue(row):
    data = transform_row(row)

    # Base fields
    fields = {
        "project": {"key": JIRA_PROJECT_KEY},
        "summary": data["summary"],
        "issuetype": {"name": "Bug"},
        "priority": {"id": map_severity_to_priority_id(data["severity"])},
        "customfield_SEVERITY": {"id": map_severity_to_customfield_id(data["severity"])},
        "labels": [label.strip() for label in data["labels"] if label.strip()]
    }

    # Composite description
    description_parts = []
    if data["description"]:
        description_parts.append(f"Issue Summary:\n{data['description']}")
    if data["recommended_fix"]:
        description_parts.append(f"Recommended Fix:\n{data['recommended_fix']}")
    if data["reference_link"]:
        description_parts.append(f"Reference Link:\n{data['reference_link']}")
    if data["screenshot_url"]:
        description_parts.append(f"Screenshot URL:\n{data['screenshot_url']}")
    if description_parts:
        full_description = "\n\n".join(description_parts)
        fields["description"] = adf_paragraph(full_description)

    # Custom fields (portfolio-safe placeholders)
    if data["wcag_guideline"]:
        fields["customfield_WCAG_GUIDELINE"] = data["wcag_guideline"]
    if data["component"]:
        fields["customfield_COMPONENT"] = data["component"]
    if data["user_impact"]:
        fields["customfield_USER_IMPACT"] = adf_paragraph(data["user_impact"])
    if data["recommended_fix"]:
        fields["customfield_RECOMMENDED_FIX"] = data["recommended_fix"][:255]
    if data["reference_link"]:
        fields["customfield_REFERENCE_LINK"] = data["reference_link"]
    if data["source_code"]:
        fields["customfield_SOURCE_CODE"] = adf_paragraph(data["source_code"])
    if data["assistive_tech"]:
        fields["customfield_ASSISTIVE_TECH"] = sanitize_text(data["assistive_tech"])
    if data["test_url"]:
        fields["customfield_TEST_URL"] = data["test_url"]
    if data["screenshot_url"]:
        fields["customfield_SCREENSHOT_URL"] = data["screenshot_url"]

    # Multi-select field (Manual or Automation)
    test_methods = [method.strip() for method in data["test_method"].split(",") if method.strip()]
    valid_methods = [m for m in test_methods if m in VALID_TEST_METHODS]
    if valid_methods:
        fields["customfield_TEST_METHODS"] = valid_methods

    return fields

# Batch runner
if __name__ == "__main__":
    csv_path = "WCAG_AuditAmazon.csv"  # Portfolio-safe path

    if not os.path.exists(csv_path):
        print(f"CSV file not found at: {csv_path}")
        exit(1)

    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            fields = create_jira_issue(row)
            issue_data = {"fields": fields}

            # Optional: log payload for debugging
            print(json.dumps(issue_data, indent=2))

            # Uncomment below to send to Jira (requires real credentials)
            # response = requests.post(
            #     f"{JIRA_BASE_URL}/rest/api/3/issue",
            #     headers=auth_header,
            #     json=issue_data
            # )
            # if response.status_code == 201:
            #     print(f"Issue created: {response.json()['key']}")
            # else:
            #     print(f"Failed to create issue: {response.status_code} - {response.text}")

# CUSTOM FIELD REFERENCE (portfolio-safe)
# CSV Column           Jira Field Name         Field Placeholder
# Summary              Summary                summary
# Issue Summary        Description            description
# Severity             Severity               customfield_SEVERITY
# WCAG Guideline       WCAG Guideline         customfield_WCAG_GUIDELINE
# User Impact          User Impact            customfield_USER_IMPACT
# Recommended Fix      Recommended Fix        customfield_RECOMMENDED_FIX
# Reference Link       Reference Link         customfield_REFERENCE_LINK
# Source Code          Source Code            customfield_SOURCE_CODE
# Assistive Tech Tested Assistive Tech Tested customfield_ASSISTIVE_TECH
# Manual or Automation Manual or Automation   customfield_TEST_METHODS
# Screenshot URL       Screenshot URL         customfield_SCREENSHOT_URL
# Component            Component              customfield_COMPONENT
# Test URL             Test URL               customfield_TEST_URL
# Labels               Labels                 labels
