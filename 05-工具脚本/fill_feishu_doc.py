# -*- coding: utf-8 -*-
import requests, json, time

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "TtCNddwWioPTnFxm26wcfpOznpf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

def text_block(content, bold=False):
    style = {"bold": True} if bold else {}
    return {
        "block_type": 2,
        "text": {
            "elements": [{"text_run": {"content": content, "text_element_style": style}}],
            "style": {}
        }
    }

def heading_block(content, level=1):
    t = "heading1" if level == 1 else "heading2" if level == 2 else "heading3"
    return {
        "block_type": level + 2,
        t: {
            "elements": [{"text_run": {"content": content, "text_element_style": {"bold": True}}}]
        }
    }

def bullet_block(content):
    return {
        "block_type": 16,
        "bullet": {
            "elements": [{"text_run": {"content": content, "text_element_style": {}}}]
        }
    }

def divider_block():
    return {"block_type": 22, "divider": {}}

def quote_block(content):
    return {
        "block_type": 15,
        "quote": {
            "elements": [{"text_run": {"content": content, "text_element_style": {}}}]
        }
    }

all_blocks = [
    divider_block(),
    text_block("每天填一次，一周后你会看到变化。10分钟搞定。"),
    divider_block(),
    heading_block("今天我做了什么", 2),
    text_block("(列出2-3件真实完成的事，不要列学了什么，列做完了什么)"),
    text_block("1. "),
    text_block("2. "),
    text_block("3. "),
    text_block(""),
    heading_block("今天没做成什么", 2),
    text_block("(1件就够了，只需要觉察)"),
    text_block("1. "),
    text_block(""),
    heading_block("今天最有价值的1件事", 2),
    text_block("(问自己：如果今天只做一件事，是哪件？)"),
    quote_block(""),
    text_block(""),
    heading_block("今天的一个觉察", 2),
    text_block("(任何让你有情绪、有启发的瞬间，一句话)"),
    quote_block(""),
    text_block(""),
    heading_block("明天最重要的一件事", 2),
    text_block("(明天至少完成这一件，其他都是加分项)"),
    quote_block(""),
    divider_block(),
    heading_block("每周复盘(周日填)", 2),
    bullet_block("这周做到了什么？"),
    quote_block(""),
    text_block(""),
    bullet_block("这周没做到什么？"),
    quote_block(""),
    text_block(""),
    bullet_block("下周最重要的1件事？"),
    quote_block(""),
    divider_block(),
    heading_block("使用说明", 3),
    bullet_block("不要写超过10分钟"),
    bullet_block("「最有价值的1件事」是第一优先级，其他可以空"),
    bullet_block("每周日花15分钟做周复盘"),
    bullet_block("重点是「做完了什么」，不是「做了什么」"),
]

for i in range(0, len(all_blocks), 10):
    batch = all_blocks[i:i+10]
    data = {"document_id": DOC_ID, "block_id": DOC_ID, "children": batch, "index": -1}
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}/children",
        headers=headers, json=data
    )
    r = resp.json()
    if r.get("code") == 0:
        print(f"OK: batch {i//10+1} ({len(batch)} blocks)")
    else:
        print(f"FAIL: batch {i//10+1}: {r.get('code')} {r.get('msg')}")
    time.sleep(0.3)

print(f"\n完成: https://l4s19706fp.feishu.cn/docx/{DOC_ID}")
