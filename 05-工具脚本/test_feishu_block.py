# -*- coding: utf-8 -*-
import requests, json

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_ID = "TtCNddwWioPTnFxm26wcfpOznpf"

resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
    "app_id": APP_ID, "app_secret": APP_SECRET
})
token = resp.json()["tenant_access_token"]
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"}

# Try adding one simple block
data = {
    "document_id": DOC_ID,
    "block_id": DOC_ID,
    "children": [
        {
            "block_type": 2,
            "text": {
                "elements": [
                    {
                        "text_run": {
                            "content": "hello world test 123",
                            "text_element_style": {}
                        }
                    }
                ],
                "style": {}
            }
        }
    ],
    "index": -1
}

resp = requests.post(
    f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_ID}/blocks/{DOC_ID}/children",
    headers=headers, json=data
)
r = resp.json()
print(json.dumps(r, ensure_ascii=False, indent=2))
