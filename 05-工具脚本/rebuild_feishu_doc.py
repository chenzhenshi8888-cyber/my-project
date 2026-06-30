# -*- coding: utf-8 -*-
"""Delete old doc and create a new one with proper content."""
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
if r.get("code") != 0:
    print(f"创建失败: {r}")
    exit(1)
doc_id = r["data"]["document"]["document_id"]
print(f"新文档创建: {doc_id}")

# Write content using heading, bullet, and quote blocks properly
all_content = []

# Helper functions
def h1(t):
    return {"block_type": 3, "heading1": {"elements": [{"text_run": {"content": t, "text_element_style": {"bold": True}}}]}}

def h2(t):
    return {"block_type": 4, "heading2": {"elements": [{"text_run": {"content": t, "text_element_style": {"bold": True}}}]}}

def h3(t):
    return {"block_type": 5, "heading3": {"elements": [{"text_run": {"content": t, "text_element_style": {"bold": True}}}]}}

def text(t):
    return {"block_type": 2, "text": {"elements": [{"text_run": {"content": t, "text_element_style": {}}}], "style": {}}}

def quote(t):
    return {"block_type": 15, "quote": {"elements": [{"text_run": {"content": t, "text_element_style": {}}}]}}

def bullet(t):
    return {"block_type": 16, "bullet": {"elements": [{"text_run": {"content": t, "text_element_style": {}}}]}}

def divider():
    return {"block_type": 22, "divider": {}}

# Build content
all_content.append(text("每天填一次，一周后你会看到变化。10分钟搞定，不要写长篇大论。"))
all_content.append(text(""))
all_content.append(h2("一、今天我做了什么"))
all_content.append(text("（列出2-3件真实完成的事，不要列「学了什么」，列「做完了什么」）"))
all_content.append(bullet("1. "))
all_content.append(bullet("2. "))
all_content.append(bullet("3. "))
all_content.append(text(""))
all_content.append(h2("二、今天没做成什么"))
all_content.append(text("（1件就够了，不需要自我批判，只需要觉察）"))
all_content.append(bullet("1. "))
all_content.append(text(""))
all_content.append(h2("三、今天最有价值的1件事"))
all_content.append(text("（问自己：如果今天只做一件事，是哪件？）"))
all_content.append(quote("在这里填写"))
all_content.append(text(""))
all_content.append(h2("四、今天的一个觉察"))
all_content.append(text("（任何让你有情绪、有启发的瞬间，一句话）"))
all_content.append(quote("在这里填写"))
all_content.append(text(""))
all_content.append(h2("五、明天最重要的一件事"))
all_content.append(text("（明天至少完成这一件，其他都是加分项）"))
all_content.append(quote("在这里填写"))
all_content.append(text(""))
all_content.append(divider())
all_content.append(h2("每周复盘（周日填）"))
all_content.append(bullet("这周做到了什么？"))
all_content.append(quote(""))
all_content.append(bullet("这周没做到什么？"))
all_content.append(quote(""))
all_content.append(bullet("下周最重要的1件事？"))
all_content.append(quote(""))
all_content.append(divider())
all_content.append(h3("使用说明"))
all_content.append(bullet("不要写超过10分钟"))
all_content.append(bullet("「最有价值的1件事」是第一优先级，其他可以空"))
all_content.append(bullet("每周日花15分钟做周复盘"))
all_content.append(bullet("重点是「做完了什么」，不是「做了什么」"))
all_content.append(text(""))
all_content.append(divider())
all_content.append(h2("示范填写（6月22日）"))
all_content.append(text(""))
all_content.append(h3("今天我做了什么"))
all_content.append(bullet("写了飞书日记，复盘了为什么每天瞎忙"))
all_content.append(bullet("跟Claude深度聊了一轮，挖出了自己的核心问题"))
all_content.append(bullet("生成了一份每日复盘模板"))
all_content.append(text(""))
all_content.append(h3("今天没做成什么"))
all_content.append(bullet("还是没有拍视频"))
all_content.append(text(""))
all_content.append(h3("今天最有价值的1件事"))
all_content.append(quote("想清楚了一个事：我不是没产品，是不敢把每天在用的东西打包给别人用"))
all_content.append(text(""))
all_content.append(h3("今天的一个觉察"))
all_content.append(quote("学AI不会让我变强，它只是让我的强和弱都暴露得更快"))
all_content.append(text(""))
all_content.append(h3("明天最重要的一件事"))
all_content.append(quote("拍一条视频：用AI一个月后的真实感受"))

# Write in batches of 5
for i in range(0, len(all_content), 5):
    batch = all_content[i:i+5]
    data = {"document_id": doc_id, "block_id": doc_id, "children": batch, "index": -1}
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children",
        headers=headers, json=data
    )
    r = resp.json()
    if r.get("code") == 0:
        print(f"OK batch {i//5+1}")
    else:
        print(f"FAIL batch {i//5+1}: {r.get('code')} {r.get('msg')}")
        # Try one by one
        for j, block in enumerate(batch):
            d2 = {"document_id": doc_id, "block_id": doc_id, "children": [block], "index": -1}
            r2 = requests.post(
                f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children",
                headers=headers, json=d2
            )
            rr = r2.json()
            bt = block.get("block_type")
            txt = ""
            for key in ["text", "heading1", "heading2", "heading3", "bullet", "quote"]:
                if key in block:
                    txt = "".join(e.get("text_run", {}).get("content", "") for e in block[key].get("elements", []))
                    break
            status = "OK" if rr.get("code") == 0 else f"FAIL({rr.get('code')})"
            print(f"  {status}: [{bt}] {txt[:20]}")
    time.sleep(0.3)

# Try to share
share_data = {"member_type": "openid", "member_id": "ou_2342469c06f1f954d36de5454352f906", "perm": "full_access"}
resp = requests.post(
    f"https://open.feishu.cn/open-apis/drive/v1/permissions/{doc_id}/members?type=user&need_notification=false",
    headers=headers, json=share_data
)
sr = resp.json()
print(f"\n分享结果: code={sr.get('code')} msg={sr.get('msg')}")

print(f"\n链接: https://l4s19706fp.feishu.cn/docx/{doc_id}")
print("打开后直接刷新页面就能看到内容")
