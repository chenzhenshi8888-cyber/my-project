"""
飞书记录写入 — debug版本
"""
import json
import requests
from feishu_config import load_config, get_tenant_token

DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {
    'Authorization': f'Bearer {token}',
    'Content-Type': 'application/json; charset=utf-8'
}

# 先测试连接 - 获取文档信息
resp = requests.get(
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}',
    headers=headers
)
print(f"Status: {resp.status_code}")
print(f"Response: {resp.text[:1000]}")

if resp.status_code == 200:
    data = resp.json()
    print(f"\n文档标题: {data.get('data', {}).get('document', {}).get('title', '')}")

    # 尝试创建一个小block测试
    test_body = {
        "children": [
            {
                "block_type": 2,
                "text": {
                    "elements": [{"text_run": {"content": "测试-勿删-"}}],
                    "style": {}
                }
            }
        ]
    }
    print("\n正在写入测试block...")
    resp2 = requests.post(
        f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children/batch_create',
        headers=headers,
        json=test_body
    )
    print(f"Write Status: {resp2.status_code}")
    print(f"Write Response: {resp2.text[:1000]}")
