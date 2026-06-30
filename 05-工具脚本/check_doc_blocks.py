# -*- coding: utf-8 -*-
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "T9fSd8i8Fog1vmxqRGYcIoycnZf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}"}

# Get all blocks
resp = requests.get(
    f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}/children?page_size=500",
    headers=headers
)
r = resp.json()
items = r.get("data", {}).get("items", [])
print(f"共 {len(items)} 个blocks:")

# Check page revision
resp2 = requests.get(f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}", headers=headers)
page = resp2.json()
rev = page.get("data", {}).get("block", {}).get("revision_id", "?")
print(f"修订版本: {rev}")

for item in items:
    btype = item.get("block_type")
    block_id = item.get("block_id", "")[:16]

    # Get text content
    if btype == 2:  # text
        elems = item.get("text", {}).get("elements", [])
        content = "".join(e.get("text_run", {}).get("content", "") for e in elems)
    elif btype == 15:  # quote
        elems = item.get("quote", {}).get("elements", [])
        content = "".join(e.get("text_run", {}).get("content", "") for e in elems)
    elif btype == 16:  # bullet
        elems = item.get("bullet", {}).get("elements", [])
        content = "".join(e.get("text_run", {}).get("content", "") for e in elems)
    elif btype in (3, 4, 5):  # headings
        key = "heading1" if btype == 3 else "heading2" if btype == 4 else "heading3"
        elems = item.get(key, {}).get("elements", [])
        content = "".join(e.get("text_run", {}).get("content", "") for e in elems)
    elif btype == 22:  # divider
        content = "---分割线---"
    else:
        content = f"[type={btype}]"

    print(f"  {block_id} | {content}")
