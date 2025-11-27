import requests
import json

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# Your webhook URL (replace with your ngrok URL)
WEBHOOK_URL = "http://localhost:5000/webhook"

# Test data
test_lead = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "linkedInUrl": "https://www.linkedin.com/in/johndoe"
}


def test_webhook():
    """Test the webhook endpoint"""
    print("Testing webhook...")
    print(f"Sending data to: {WEBHOOK_URL}")
    print(f"Data: {json.dumps(test_lead, indent=2)}")

    try:
        response = requests.post(
            WEBHOOK_URL,
            json=test_lead,
            headers={'Content-Type': 'application/json'}
        )

        print(f"\nResponse Status: {response.status_code}")
        print(f"Response Body: {json.dumps(response.json(), indent=2)}")

        return response.status_code == 200

    except requests.exceptions.RequestException as e:
        print(f"Error: {str(e)}")
        return False


def test_health():
    """Test the health check endpoint"""
    health_url = WEBHOOK_URL.replace('/webhook', '/health')
    print(f"\nTesting health endpoint: {health_url}")

    try:
        response = requests.get(health_url)
        print(f"Health Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except requests.exceptions.RequestException as e:
        print(f"Error: {str(e)}")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("WEBHOOK TEST SCRIPT")
    print("=" * 60)

    # Test health endpoint first
    health_ok = test_health()

    if health_ok:
        print("\n" + "=" * 60)
        # Test webhook endpoint
        webhook_ok = test_webhook()

        if webhook_ok:
            print("\n✅ All tests passed!")
        else:
            print("\n❌ Webhook test failed!")
    else:
        print("\n❌ Server is not running or health check failed!")