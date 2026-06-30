# -*- coding: utf-8 -*-
"""Clean up test blocks and duplicates."""
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "TtCNddwWioPTnFxm26wcfpOznpf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

# Get all blocks
resp = requests.get(
    f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}/children?page_size=500",
    headers=headers
)
r = resp.json()
if r.get("code") != 0:
    print(f"获取blocks失败: {r}")
    exit(1)

items = r.get("data", {}).get("items", [])
print(f"共 {len(items)} 个blocks:")

# Find test blocks and duplicate section
test_ids = []
for item in items:
    btype = item.get("block_type")
    if btype == 2:  # text block
        elems = item.get("text", {}).get("elements", [])
        content = ""
        for e in elems:
            content += e.get("text_run", {}).get("content", "")
        if "hello world" in content or content.strip() == "test quote":
            test_ids.append(item["block_id"])
            print(f"  找到测试块: '{content}' -> {item['block_id']}")

if test_ids:
    # Delete test blocks
    data = {"document_id": DOC_ID, "block_id": DOC_ID, "children": test_ids}
    resp = requests.delete(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}/children/batch_delete",
        headers=headers, json=data
    )
    r = resp.json()
    print(f"删除结果: {r.get('code')} {r.get('msg')}")
else:
    print("没有找到测试块")

print(f"\n打开查看: https://l4s19706fp.feishu.cn/docx/{DOC_ID}")
