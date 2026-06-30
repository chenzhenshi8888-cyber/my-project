# -*- coding: utf-8 -*-
"""Add remaining content - only text blocks, one by one."""
import requests, json, time

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "TtCNddwWioPTnFxm26wcfpOznpf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

lines = [
    "━━━━━━━━━━━━━━━━━━",
    "今天的一个觉察",
    "(任何让你有情绪、有启发的瞬间，一句话)",
    "",
    "明天最重要的一件事",
    "(明天至少完成这一件，其他都是加分项)",
    "",
    "━━━━━━━━━━━━━━━━━━",
    "每周复盘(周日填)",
    "这周做到了什么？",
    "",
    "这周没做到什么？",
    "",
    "下周最重要的1件事？",
    "",
    "━━━━━━━━━━━━━━━━━━",
    "使用说明",
    "- 不要写超过10分钟",
    "- 最有价值的1件事是第一优先级，其他可以空",
    "- 每周日花15分钟做周复盘",
    "- 重点是做完了什么，不是做了什么",
]

for line in lines:
    block = {
        "block_type": 2,
        "text": {
            "elements": [{"text_run": {"content": line, "text_element_style": {}}}],
            "style": {}
        }
    }
    data = {"document_id": DOC_ID, "block_id": DOC_ID, "children": [block], "index": -1}
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}/children",
        headers=headers, json=data
    )
    r = resp.json()
    status = "OK" if r.get("code") == 0 else f"FAIL({r.get('code')})"
    print(f"{status}: {line[:30]}")
    time.sleep(0.2)

print(f"\n完成！打开查看: https://l4s19706fp.feishu.cn/docx/{DOC_ID}")
