# -*- coding: utf-8 -*-
"""Create doc with only text, heading, quote blocks (no bullet)."""
import requests, json, time

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

# Create new doc
resp = requests.post("https://open.feishu.cn/open-apis/docx/v1/documents", json={"title": "每日复盘模板"}, headers=headers)
r = resp.json()
doc_id = r["data"]["document"]["document_id"]
print(f"文档创建: {doc_id}")

def text(t):
    return {"block_type": 2, "text": {"elements": [{"text_run": {"content": t, "text_element_style": {}}}], "style": {}}}

def h2(t):
    return {"block_type": 4, "heading2": {"elements": [{"text_run": {"content": t, "text_element_style": {"bold": True}}}]}}

def h3(t):
    return {"block_type": 5, "heading3": {"elements": [{"text_run": {"content": t, "text_element_style": {"bold": True}}}]}}

def quote(t):
    return {"block_type": 15, "quote": {"elements": [{"text_run": {"content": t, "text_element_style": {}}}]}}

def div():
    return {"block_type": 22, "divider": {}}

blocks = [
    text("每天填一次，一周后你会看到变化。10分钟搞定。"),
    text(""),
    h2("今天我做了什么"),
    text("（列出2-3件真实完成的事）"),
    text("1. "),
    text("2. "),
    text("3. "),
    text(""),
    h2("今天没做成什么"),
    text("（1件就够了，只需要觉察）"),
    text("1. "),
    text(""),
    h2("今天最有价值的1件事"),
    text("（问自己：如果今天只做一件事，是哪件？）"),
    quote("（在这里填写）"),
    text(""),
    h2("今天的一个觉察"),
    text("（任何让你有情绪、有启发的瞬间，一句话）"),
    quote("（在这里填写）"),
    text(""),
    h2("明天最重要的一件事"),
    text("（明天至少完成这一件，其他都是加分项）"),
    quote("（在这里填写）"),
    text(""),
    div(),
    h2("每周复盘（周日填）"),
    text("- 这周做到了什么？"),
    quote("（在这里填写）"),
    text("- 这周没做到什么？"),
    quote("（在这里填写）"),
    text("- 下周最重要的1件事？"),
    quote("（在这里填写）"),
    div(),
    h3("使用说明"),
    text("- 不要写超过10分钟"),
    text("- 「最有价值的1件事」是第一优先级，其他可以空"),
    text("- 每周日花15分钟做周复盘"),
    text("- 重点是「做完了什么」，不是「做了什么」"),
    text(""),
    div(),
    h2("示范（6月22日）"),
    h3("今天我做了什么"),
    text("1. 写了飞书日记，复盘了为什么每天瞎忙"),
    text("2. 跟Claude深度聊了一轮，挖出了自己的核心问题"),
    text("3. 生成了一份每日复盘模板"),
    text(""),
    h3("今天最有价值的1件事"),
    quote("想清楚了一个事：我不是没产品，是不敢把每天在用的东西打包给别人用"),
    text(""),
    h3("今天的一个觉察"),
    quote("学AI不会让我变强，它只是让我的强和弱都暴露得更快"),
    text(""),
    h3("明天最重要的一件事"),
    quote("拍一条视频：用AI一个月后的真实感受"),
]

for i in range(0, len(blocks), 5):
    batch = blocks[i:i+5]
    data = {"document_id": doc_id, "block_id": doc_id, "children": batch, "index": -1}
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children",
        headers=headers, json=data
    )
    r = resp.json()
    if r.get("code") == 0:
        print(f"OK batch {i//5+1}")
    else:
        print(f"FAIL batch {i//5+1}: {r.get('code')} - 逐个尝试...")
        for j, block in enumerate(batch):
            d2 = {"document_id": doc_id, "block_id": doc_id, "children": [block], "index": -1}
            r2 = requests.post(
                f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children",
                headers=headers, json=d2
            )
            rr = r2.json()
            txt = ""
            bt = block.get("block_type")
            for k in ["text", "heading2", "heading3", "quote", "divider"]:
                if k in block:
                    txt = "".join(e.get("text_run", {}).get("content", "") for e in block[k].get("elements", []))
                    break
            print(f"  {'OK' if rr.get('code')==0 else 'FAIL'}: [{bt}] {txt[:20]}")
    time.sleep(0.2)

print(f"\n链接: https://l4s19706fp.feishu.cn/docx/{doc_id}")
