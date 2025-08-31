from flask import Flask, request, jsonify
import csv
import io
import requests
import base64
import json

app = Flask(__name__)

print("🚀 Starting Flask app...")

# 🔐 Jira setup (portfolio-safe)
JIRA_BASE_URL = "https://your-domain.atlassian.net"
JIRA_EMAIL = "your-email@example.com"
JIRA_API_TOKEN = "YOUR_API_TOKEN"
JIRA_PROJECT_KEY = "YOUR_PROJECT_KEY"

# 🛡️ Auth header using basic auth
auth_string = f"{JIRA_EMAIL}:{JIRA_API_TOKEN}"
auth_header = {
    "Authorization": f"Basic {base64.b64encode(auth_string.encode()).decode()}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

# 🧼 Helper: sanitize text fields
def sanitize_text(text):
    return text.replace("\n", " ").strip()

# 🎯 Helper: map severity to Jira priority
def map_severity_to_priority(severity):
    severity_map = {
        "Critical": "Highest",
        "High": "High",
        "Medium": "Medium",
        "Low": "Low"
    }
    return severity_map.get(severity, "Medium")

# 🔄 Helper: transform CSV row into structured data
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
        "screenshot_url": row.get("Screenshot URL ", ""),  # Note trailing space
        "component": row.get("Component", ""),
        "test_url": row.get("Test URL", ""),
        "labels": row.get("Labels", "").split(",")
    }

# 🌐 Root route
@app.route("/")
def home():
    print("Root route accessed")
    return "<h1>Hello, Flask is alive!</h1><p>If you're seeing this, the server is working.</p>"

# 📤 CSV upload route
@app.route("/upload-csv", methods=["POST"])
def upload_csv():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    stream = io.StringIO(file.stream.read().decode("UTF8"), newline=None)
    reader = csv.DictReader(stream)

    issue_updates = []

    for row in reader:
        data = transform_row(row)

        # Build composite description (ADF)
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
            adf_description = {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"type": "text", "text": sanitize_text(full_description)}
                        ]
                    }
                ]
            }
        else:
            adf_description = None

        # Build issue payload with custom fields
        fields = {
            "project": {"key": JIRA_PROJECT_KEY},
            "summary": data["summary"],
            "issuetype": {"name": "Bug"},
            "labels": [label.strip() for label in data["labels"] if label.strip()],
            "priority": {"name": map_severity_to_priority(data["severity"])}
        }
        if adf_description:
            fields["description"] = adf_description
        if data["wcag_guideline"]:
            fields["customfield_WCAG_GUIDELINE"] = data["wcag_guideline"]
        if data["component"]:
            fields["customfield_COMPONENT"] = data["component"]
        if data["user_impact"]:
            fields["customfield_USER_IMPACT"] = {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"type": "text", "text": sanitize_text(data["user_impact"])}
                        ]
                    }
                ]
            }
        if data["recommended_fix"]:
            fields["customfield_RECOMMENDED_FIX"] = data["recommended_fix"][:255]
        if data["reference_link"]:
            fields["customfield_REFERENCE_LINK"] = data["reference_link"]
        if data["source_code"]:
            fields["customfield_SOURCE_CODE"] = {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"type": "text", "text": sanitize_text(data["source_code"])}
                        ]
                    }
                ]
            }
        if data["assistive_tech"]:
            fields["customfield_ASSISTIVE_TECH"] = sanitize_text(data["assistive_tech"])
        if data["test_url"]:
            fields["customfield_TEST_URL"] = data["test_url"]
        if data["screenshot_url"]:
            fields["customfield_SCREENSHOT_URL"] = data["screenshot_url"]
        test_methods = [method.strip() for method in data["test_method"].split(",") if method.strip()]
        valid_methods = [m for m in test_methods if m in ["Manual", "Automation", "Hybrid"]]
        if valid_methods:
            fields["customfield_TEST_METHODS"] = valid_methods

        issue_payload = {"fields": fields}
        issue_updates.append(issue_payload)

    bulk_payload = { "issueUpdates": issue_updates }

    print("📦 Payload being sent to Jira:\n", json.dumps(bulk_payload, indent=2))

    # Uncomment below to send to Jira (requires real credentials)
    # response = requests.post(
    #     f"{JIRA_BASE_URL}/rest/api/3/issue/bulk",
    #     headers=auth_header,
    #     json=bulk_payload
    # )
    # print("🧾 Jira response:", response.status_code, response.text)
    # if response.status_code == 201:
    #     created_issues = [
    #         f"{JIRA_BASE_URL}/browse/{issue['key']}"
    #         for issue in response.json().get("issues", [])
    #     ]
    # else:
    #     created_issues = [f"Error: {response.status_code} - {response.text}"]
    # return jsonify({"created_issues": created_issues})

    return jsonify({"message": "Portfolio-safe: payload printed to console. Uncomment code to send to Jira."})

# 🚀 Run the app
if __name__ == "__main__":
    app.run(debug=True)
