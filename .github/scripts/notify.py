import json, os, sys
import requests
from google.oauth2 import service_account
from google.auth.transport.requests import Request

sa = os.environ.get("FCM_SERVICE_ACCOUNT", "").strip()
if not sa:
    print("No FCM_SERVICE_ACCOUNT secret, skipping notification")
    sys.exit(0)

with open("daily.json", encoding="utf-8") as f:
    daily = json.load(f)
if not daily:
    sys.exit(0)
text = daily[-1]["text"]

info = json.loads(sa)
creds = service_account.Credentials.from_service_account_info(
    info, scopes=["https://www.googleapis.com/auth/firebase.messaging"])
creds.refresh(Request())

url = "https://fcm.googleapis.com/v1/projects/%s/messages:send" % info["project_id"]
body = {"message": {
    "topic": "daily",
    "notification": {"title": "یه نامه‌ی جدید برات اومده 💜", "body": text},
    "android": {"priority": "HIGH"}
}}
r = requests.post(url, headers={"Authorization": "Bearer " + creds.token}, json=body, timeout=30)
print(r.status_code, r.text)
if r.status_code >= 300:
    sys.exit(1)