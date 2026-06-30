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

resp = requests.get(f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/raw_content", headers=headers)
content = resp.json()["data"]["content"]

# Save and display
with open("C:\\Users\\CCC\\doc_verified.txt", "w", encoding="utf-8") as f:
    f.write(content)
print(content[-400:])
print(f"\n总字数: {len(content)}")
