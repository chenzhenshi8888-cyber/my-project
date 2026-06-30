# -*- coding: utf-8 -*-
import requests

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}"}

DOC_ID = "T9fSd8i8Fog1vmxqRGYcIoycnZf"

# Simply check if doc exists via docx API
resp = requests.get(f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}", headers=headers)
print(f"docx get doc: {resp.status_code}")
print(resp.text[:300])
