# -*- coding: utf-8 -*-
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

DOC_ID = "T9fSd8i8Fog1vmxqRGYcIoycnZf"

# Check doc metadata
resp = requests.get(f"https://open.feishu.cn/open-apis/drive/v1/metas/batch_query", headers=headers, json={
    "request_docs": [{"doc_token": DOC_ID, "obj_type": "docx"}]
})
print(f"meta: {resp.json()}")

# Check file stat
resp = requests.get(f"https://open.feishu.cn/open-apis/drive/v1/files/{DOC_ID}?type=docx", headers=headers)
print(f"file stat: {resp.json()}")

# Check permission list
resp = requests.get(f"https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_ID}/members?type=user", headers=headers)
print(f"perm list: {resp.json()}")
