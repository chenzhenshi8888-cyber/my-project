"""
调试飞书文档写入
"""
import json, requests, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from feishu_config import load_config, get_tenant_token

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {
    'Authorization': f'Bearer {token}',
    'Content-Type': 'application/json; charset=utf-8'
}

DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'

# 先用GET获取文档详情
resp = requests.get(
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}',
    headers=headers
)
doc_data = resp.json()
rev = doc_data.get('data', {}).get('document', {}).get('revision_id', 'unknown')
print(f"当前版本: {rev}")

# 尝试写入一个简单的文本块
body = {
    "children": [
        {
            "block_type": 2,
            "text": {
                "elements": [
                    {"text_run": {"content": "test 123"}}
                ],
                "style": {}
            }
        }
    ]
}

print(f"\nPOST body (first 200 chars): {json.dumps(body, ensure_ascii=False)[:200]}")

resp = requests.post(
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children/batch_create',
    headers=headers,
    json=body
)

print(f"\nPOST Status: {resp.status_code}")
print(f"POST Headers: {dict(resp.headers)}")
print(f"POST URL: {resp.url}")
print(f"POST Response: {resp.text[:1000]}")
