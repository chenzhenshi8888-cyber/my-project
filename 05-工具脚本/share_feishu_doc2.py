# -*- coding: utf-8 -*-
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "TtCNddwWioPTnFxm26wcfpOznpf"
USER_OPEN_ID = "ou_2342469c06f1f954d36de5454352f906"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

# Try adding as editor
data = {
    "member_type": "openid",
    "member_id": USER_OPEN_ID,
    "perm": "edit"
}
resp = requests.post(
    f"https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_ID}/members?type=user&need_notification=false",
    headers=headers, json=data
)
r = resp.json()
print(f"添加编辑权限: code={r.get('code')}, msg={r.get('msg')}")

if r.get("code") == 0:
    print("✅ 你已经有编辑权限了，去飞书打开就能直接编辑！")
else:
    # Try transfer ownership
    print("尝试转移所有权...")
    data2 = {"need_notification": False, "openid": USER_OPEN_ID, "permanent": False}
    resp2 = requests.post(
        f"https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_ID}/members/transfer_ownership",
        headers=headers, json=data2
    )
    try:
        r2 = resp2.json()
        print(f"转移所有权: code={r2.get('code')}, msg={r2.get('msg')}")
    except:
        print(f"返回内容: {resp2.text[:200]}")

print(f"\n链接: https://l4s19706fp.feishu.cn/docx/{DOC_ID}")
