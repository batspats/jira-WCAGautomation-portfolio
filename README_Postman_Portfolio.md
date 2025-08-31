# Portfolio-Safe Postman Collection for JIRA Automation

This Postman collection demonstrates how to interact with the portfolio-safe Flask JIRA automation app.

## Features
- Upload a CSV file to the Flask API
- Portfolio-safe: No sensitive info included

## How to Use
1. Import `Postman_JiraAutomation_Portfolio.json` into Postman.
2. Open the `Upload CSV to JIRA` request.
3. Set the file field to your CSV file.
4. Send the request to `http://localhost:5000/upload-csv`.

## Example Request
- Method: POST
- URL: `http://localhost:5000/upload-csv`
- Body: form-data, key=`file`, type=`file`, value=`your-csv-file.csv`

## Notes
1. **POST URL:**
   - The default URL in this collection is `http://localhost:5000/upload-csv`.
   - If your Flask app starts on a different port or host, update the Postman request URL to match what Flask prints when starting (e.g., `http://127.0.0.1:5000/upload-csv`).

2. **Authentication:**
   - This portfolio-safe app uses basic authentication in the code, but the Postman request does not require additional authentication unless you modify the app to require it.
   - If you add authentication, set it up in the Postman request under the "Authorization" tab (e.g., Basic Auth with your email and API token).

3. **Body Setup (form-data):**
   - In Postman, set the request body type to `form-data`.
   - Add a key named `file`, set the type to `File`, and select your CSV file to upload.
   - Example:
     | Key  | Type | Value           |
     |------|------|-----------------|
     | file | File | yourfile.csv    |

## Note
Make sure to start the Flask app (`python app_portfolio.py`) before sending requests from Postman. The API must be running locally for the collection to work.

## Flask Installation
If you do not have Flask installed, you can install it using pip:

```bash
pip install flask
```

Make sure you have Python and pip installed on your system.

## License
For portfolio and educational use. Update endpoints and authentication for production use.
