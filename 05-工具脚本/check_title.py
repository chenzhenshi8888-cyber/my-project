# -*- coding: utf-8 -*-
import requests

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "T9fSd8i8Fog1vmxqRGYcIoycnZf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}"}

# Get document info
resp = requests.get(f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}", headers=headers)
r = resp.json()
doc = r.get("data", {}).get("document", {})
print(f"Title: [{doc.get('title', 'N/A')}]")
print(f"Revision: {doc.get('revision_id')}")

# Also try the raw content again
resp = requests.get(f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/raw_content", headers=headers)
content = resp.json()["data"]["content"]
print(f"Content length: {len(content)}")
print(f"First 50 chars: [{content[:50]}]")
