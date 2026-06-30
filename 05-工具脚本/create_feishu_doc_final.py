# -*- coding: utf-8 -*-
"""Create doc in user's own space and write content."""
import requests, json, time

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
USER_OPEN_ID = "ou_2342469c06f1f954d36de5454352f906"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

# Create document with user as owner
data = {"title": "每日复盘模板"}
resp = requests.post("https://open.feishu.cn/open-apis/docx/v1/documents", json=data, headers=headers)
r = resp.json()
if r.get("code") != 0:
    print(f"创建失败: {r}")
    exit(1)

doc_id = r["data"]["document"]["document_id"]
print(f"文档已创建: {doc_id}")

# Now create a copy in user's drive space using the drive API
# Try to add the doc to user's root folder
try:
    # Add to user's root directory
    data2 = {"type": "docx", "token": doc_id}
    resp2 = requests.post(
        f"https://open.feishu.cn/open-apis/drive/v1/files/{doc_id}/copy",
        headers=headers,
        json={"name": "每日复盘模板"}
    )
    print(f"复制结果: {resp2.status_code} - {resp2.text[:200]}")
except Exception as e:
    print(f"复制失败: {e}")

# Write content directly
print("写入内容...")

def text_block(content, bold=False):
    return {
        "block_type": 2,
        "text": {
            "elements": [{"text_run": {"content": content, "text_element_style": {"bold": bold}}}],
            "style": {}
        }
    }

lines = [
    "",  # blank line after title
    "每天填一次，一周后你会看到变化。10分钟搞定。",
    "",
    "今天我做了什么",
    "(列出2-3件真实完成的事，不要列学了什么，列做完了什么)",
    "1. ",
    "2. ",
    "3. ",
    "",
    "今天没做成什么",
    "(1件就够了，只需要觉察)",
    "1. ",
    "",
    "今天最有价值的1件事",
    "(问自己：如果今天只做一件事，是哪件？)",
    "",
    "今天的一个觉察",
    "(任何让你有情绪、有启发的瞬间，一句话)",
    "",
    "明天最重要的一件事",
    "(明天至少完成这一件，其他都是加分项)",
    "",
    "",
    "每周复盘(周日填)",
    "- 这周做到了什么？",
    "- 这周没做到什么？",
    "- 下周最重要的1件事？",
    "",
    "使用说明",
    "- 不要写超过10分钟",
    "- 最有价值的1件事是第一优先级，其他可以空",
    "- 每周日花15分钟做周复盘",
    "- 重点是做完了什么，不是做了什么",
]

for line in lines:
    if line == "":
        block = {"block_type": 2, "text": {"elements": [{"text_run": {"content": " ", "text_element_style": {}}}], "style": {}}}
    else:
        block = {"block_type": 2, "text": {"elements": [{"text_run": {"content": line, "text_element_style": {}}}], "style": {}}}

    data = {"document_id": doc_id, "block_id": doc_id, "children": [block], "index": -1}
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children",
        headers=headers, json=data
    )
    r = resp.json()
    if r.get("code") != 0:
        print(f"  写入失败: {line[:20]} - {r.get('msg')}")
    time.sleep(0.1)

# Now try to share - first get permission to write
# The drive API needs a different token format. Let me check.
print(f"\n文档链接: https://l4s19706fp.feishu.cn/docx/{doc_id}")
print("正在尝试分享...")

# Try sharing with user
share_data = {
    "member_type": "openid",
    "member_id": USER_OPEN_ID,
    "perm": "full_access"
}
share_resp = requests.post(
    f"https://open.feishu.cn/open-apis/drive/v1/permissions/{doc_id}/members?type=user&need_notification=false",
    headers=headers, json=share_data
)
sr = share_resp.json()
print(f"分享结果: code={sr.get('code')}, msg={sr.get('msg')}")

if sr.get("code") != 0:
    # The doc was created by the app, the user may need to accept
    print("\n如果上面分享失败，你可以:")
    print(f"1. 打开链接: https://l4s19706fp.feishu.cn/docx/{doc_id}")
    print("2. 点右上角「分享」，输入自己的名字，设为可编辑")
    print("3. 或者直接复制内容，在你的飞书里新建文档粘贴")
