# -*- coding: utf-8 -*-
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

DOC_ID = "T9fSd8i8Fog1vmxqRGYcIoycnZf"

# Try different formats
tests = [
    # Format 1
    {"url": f"https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_ID}/members?type=user&need_notification=false",
     "body": {"member_type": "openid", "member_id": "ou_2342469c06f1f954d36de5454352f906", "perm": "full_access"}},
    # Format 2 - edit instead of full_access
    {"url": f"https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_ID}/members?type=user&need_notification=false",
     "body": {"member_type": "openid", "member_id": "ou_2342469c06f1f954d36de5454352f906", "perm": "edit"}},
    # Format 3 - diff type param
    {"url": f"https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_ID}/members?type=openid&need_notification=false",
     "body": {"member_type": "openid", "member_id": "ou_2342469c06f1f954d36de5454352f906", "perm": "edit"}},
]

for i, t in enumerate(tests):
    resp = requests.post(t["url"], headers=headers, json=t["body"])
    try:
        r = resp.json()
        print(f"Test {i+1}: code={r.get('code')} msg={r.get('msg')}")
    except:
        print(f"Test {i+1}: {resp.status_code} {resp.text[:100]}")
