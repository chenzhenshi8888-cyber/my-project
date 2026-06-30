# -*- coding: utf-8 -*-
"""Fill in today's demo content."""
import requests, json, time

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "T9fSd8i8Fog1vmxqRGYcIoycnZf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

# Write a demo filled version below the template
lines = [
    "",
    "━━━━━━━━━━━━━━━━━━━━━━━━━━",
    "以下为示范填写（6月22日）",
    "━━━━━━━━━━━━━━━━━━━━━━━━━━",
    "",
    "今天我做了什么",
    "1. 写了飞书日记，复盘了为什么每天瞎忙",
    "2. 跟Claude深度聊了一轮，挖出了自己的核心问题",
    "3. 生成了一份每日复盘模板",
    "",
    "今天没做成什么",
    "1. 还是没有拍视频",
    "",
    "今天最有价值的1件事",
    "想清楚了一个事：我不是没产品，是不敢把每天在用的东西打包给别人用",
    "",
    "今天的一个觉察",
    "学AI不会让我变强，它只是让我的强和弱都暴露得更快",
    "",
    "明天最重要的一件事",
    "拍一条视频：用AI一个月后的真实感受",
]

for line in lines:
    content = line if line else " "
    block = {"block_type": 2, "text": {"elements": [{"text_run": {"content": content, "text_element_style": {}}}], "style": {}}}
    data = {"document_id": DOC_ID, "block_id": DOC_ID, "children": [block], "index": -1}
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}/children",
        headers=headers, json=data
    )
    print(f"{'OK' if resp.json().get('code') == 0 else 'FAIL'}: {line[:30]}")
    time.sleep(0.1)

print(f"\n完成！打开查看: https://l4s19706fp.feishu.cn/docx/{DOC_ID}")
