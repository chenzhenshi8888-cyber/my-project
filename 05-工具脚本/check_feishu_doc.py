# -*- coding: utf-8 -*-
"""Read the Feishu doc to verify content."""
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "TtCNddwWioPTnFxm26wcfpOznpf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

# Get raw content
resp = requests.get(f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/raw_content", headers=headers)
r = resp.json()
if r.get("code") == 0:
    content = r["data"]["content"]
    print(content[:600])
    print(f"\n总字数: {len(content)}")
else:
    print(f"获取失败: {r}")
