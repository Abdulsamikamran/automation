import os
from pyngrok import ngrok
from dotenv import load_dotenv
import subprocess
import sys

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# Load environment variables
load_dotenv()


def start_ngrok_tunnel():
    """Start ngrok tunnel and return the public URL"""
    # Get ngrok auth token from environment if available
    ngrok_token = "34vFrQ202HZttND7nmthLBWJly9_5nnHbqAPqQSnRYvdUGewg"
    # ngrok_token = os.getenv('351nue9Kbbe7nFCctAFvxC572Kw_49xMrCvw3ch7Dkgk85Jcu')

    if ngrok_token:
        ngrok.set_auth_token(ngrok_token)

    # Start ngrok tunnel on port 5000
    public_url = ngrok.connect(5000, bind_tls=True)
    print("\n" + "=" * 60)
    print("🚀 NGROK TUNNEL STARTED")
    print("=" * 60)
    print(f"📍 Public URL: {public_url}")
    print(f"📍 Webhook Endpoint: {public_url}/webhook")
    print(f"📍 Health Check: {public_url}/health")
    print("=" * 60 + "\n")

    return public_url


if __name__ == "__main__":
    try:
        # Start ngrok tunnel
        public_url = start_ngrok_tunnel()

        # Start Flask app
        print("Starting Flask application...")
        subprocess.run([sys.executable, "heyreach_webhook.py"])

    except KeyboardInterrupt:
        print("\n\nShutting down...")
        ngrok.kill()
    except Exception as e:
        print(f"Error: {str(e)}")
        ngrok.kill()