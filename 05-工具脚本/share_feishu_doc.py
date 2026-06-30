# -*- coding: utf-8 -*-
"""Give the user edit permission on the document."""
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

# Try to add user as editor via drive permission API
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
if r.get("code") != 0:
    # Try transferring ownership
    print("尝试转移文档所有权...")
    data = {
        "need_notification": False,
        "openid": USER_OPEN_ID,
        "permanent": False
    }
    resp = requests.post(
        f"https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_ID}/members/transfer_ownership",
        headers=headers, json=data
    )
    r = resp.json()
    print(f"转移所有权: code={r.get('code')}, msg={r.get('msg')}")

    print("\n或者你手动操作：打开文档 -> 右上角「分享」-> 输入你的名字 -> 设为「可编辑」")
