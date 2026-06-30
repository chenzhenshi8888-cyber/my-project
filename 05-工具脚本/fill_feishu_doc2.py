# -*- coding: utf-8 -*-
"""Add remaining blocks one at a time to find the problem."""
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "TtCNddwWioPTnFxm26wcfpOznpf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

def add_block(doc_id, parent_id, block):
    data = {"document_id": doc_id, "block_id": parent_id, "children": [block], "index": -1}
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{parent_id}/children",
        headers=headers, json=data
    )
    return resp.json()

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

# Test quote block first
print("Testing quote block...")
r = add_block(DOC_ID, DOC_ID, quote_block("test quote"))
print(f"  quote: {r.get('code')} {r.get('msg')}")

if r.get("code") != 0:
    print("Quote block failed, trying with empty string...")
    r = add_block(DOC_ID, DOC_ID, text_block(""))
    print(f"  empty text: {r.get('code')}")

    # Try quote with non-empty
    r = add_block(DOC_ID, DOC_ID, quote_block("在这里填写"))
    print(f"  quote with text: {r.get('code')} {r.get('msg')}")
