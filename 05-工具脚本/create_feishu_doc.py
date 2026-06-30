"""在飞书创建每日复盘模板文档"""
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"

# 1. 获取token
resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID,
    "app_secret": APP_SECRET
})
token = resp.json().get("tenant_access_token", "")
if not token:
    print("获取token失败")
    exit(1)
print(f"Token获取成功")

headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

# 2. 创建文档
data = {"title": "每日复盘模板"}
resp = requests.post("https://open.feishu.cn/open-apis/docx/v1/documents", json=data, headers=headers)
r = resp.json()
print(f"创建文档结果: code={r.get('code')}, msg={r.get('msg')}")

if r.get("code") != 0:
    print(f"无文档写入权限，当前权限为只读。")
    print(f"需要去 https://open.feishu.cn/app/YOUR_FEISHU_APP_ID/auth 开通 docx:document 权限")
    exit(1)

doc_id = r["data"]["document"]["document_id"]
print(f"文档创建成功！ID: {doc_id}")
print(f"链接: https://l4s19706fp.feishu.cn/docx/{doc_id}")
