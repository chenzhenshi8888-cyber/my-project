"""
尝试不同的飞书docx写入端点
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

body = {
    "children": [{
        "block_type": 2,
        "text": {
            "elements": [{"text_run": {"content": "test123"}}],
            "style": {}
        }
    }]
}

# 尝试各种可能的端点
endpoints = [
    f'/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children',
    f'/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children/batch_create',
    f'/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children/batch_create/',
    f'/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}',
]

for ep in endpoints:
    url = f'https://open.feishu.cn{ep}'
    print(f'Trying: {ep}')
    print(f'  Method: POST' if 'batch_create' in ep or 'children' in ep else '')

    try:
        if 'batch_create' in ep or ep.endswith('children'):
            r = requests.post(url, headers=headers, json=body)
        else:
            r = requests.get(url, headers=headers)

        print(f'  Status: {r.status_code}')
        if r.text.startswith('{'):
            data = r.json()
            print(f'  Code: {data.get("code")}, Msg: {data.get("msg", "")}')
            if data.get('code') == 0:
                print('  ✅ SUCCESS!')
        else:
            print(f'  Raw: {r.text[:100]}')
    except Exception as e:
        print(f'  Error: {e}')
    print()
