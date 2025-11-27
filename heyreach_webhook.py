import os
import json
from flask import Flask, request, jsonify
import requests
from dotenv import load_dotenv

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# Load environment variables
load_dotenv()

print("HEYREACH_API_KEY:", os.getenv("HEYREACH_API_KEY"))
print("HEYREACH_API_URL:", os.getenv("HEYREACH_API_URL"))
print("LINKEDIN_ACCOUNT_ID:", os.getenv("LINKEDIN_ACCOUNT_ID"))

app = Flask(__name__)

# Configuration
HEYREACH_API_KEY = os.getenv("HEYREACH_API_KEY")
HEYREACH_API_URL = os.getenv("HEYREACH_API_URL")
LINKEDIN_ACCOUNT_ID = int(os.getenv("LINKEDIN_ACCOUNT_ID"))  # Hardcoded via env


@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        print("Received:", data)

        # -------------------------------
        # 1. Read dynamic campaign ID from GHL
        # -------------------------------
      

        # -------------------------------
        # 2. Extract Lead Information
        # -------------------------------
        custom = data.get("customData", {})
        campaign_id = custom.get("campaignId") or custom.get("campaignId")



        name = custom.get("name", data.get("name", ""))
        email = custom.get("email", data.get("email", ""))
        linkedin_url = custom.get("linkedInUrl", data.get("linkedInUrl", ""))

        if not linkedin_url:
            return jsonify({'error': 'LinkedIn URL required'}), 400

        # Name splitting
        first_name = data.get("first_name", "")
        last_name = data.get("last_name", "")

        if not first_name and not last_name and name:
            parts = name.split(" ", 1)
            first_name = parts[0]
            last_name = parts[1] if len(parts) > 1 else ""

        # -------------------------------
        # 3. Build Payload for HeyReach
        # -------------------------------
        payload = {
            "accountLeadPairs": [
                {
                    "lead": {
                        "firstName": first_name,
                        "lastName": last_name,
                        "profileUrl": linkedin_url,
                        "emailAddress": email,
                        "location": "",
                        "summary": "",
                        "companyName": "",
                        "position": "",
                        "about": "",
                        "customUserFields": []
                    },
                    "linkedInAccountId": LINKEDIN_ACCOUNT_ID  # Hardcoded
                }
            ],
            "campaignId": int(campaign_id)
        }
        print("Payload to HeyReach:", json.dumps(payload, indent=2))

        headers = {
            "X-API-KEY": HEYREACH_API_KEY,
            "Content-Type": "application/json",
            "Accept": "text/plain"
        }

        # -------------------------------
        # 4. Send Request to HeyReach
        # -------------------------------
        response = requests.post(
            HEYREACH_API_URL,
            json=payload,
            headers=headers
        )

        print("HeyReach Status:", response.status_code)
        print("HeyReach Response:", response.text)

        if response.status_code in [200, 201]:
            return jsonify({"success": True, "heyreach": response.text}), 200

        return jsonify({
            "success": False,
            "status": response.status_code,
            "response": response.text
        }), response.status_code

    except Exception as e:
        print("Error:", e)
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == '__main__':
    print("Starting HeyReach Webhook...")
    print(f"LinkedIn Account ID (Hardcoded): {LINKEDIN_ACCOUNT_ID}")
    app.run(host='0.0.0.0', port=5000, debug=True)
