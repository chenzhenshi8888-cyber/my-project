"""
测试飞书API端点
"""
import json, requests
from feishu_config import load_config, get_tenant_token

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json; charset=utf-8'}

DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'

urls = [
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}',
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}',
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children?page_size=3',
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/raw_content',
]

for url in urls:
    try:
        r = requests.get(url, headers=headers)
        label = url.split('/open-apis')[1]
        print(f'GET {label}')
        print(f'  Status: {r.status_code}')
        if r.text.startswith('{'):
            data = r.json()
            code = data.get('code')
            print(f'  Code: {code}, Msg: {data.get("msg", "")}')
            if code == 0:
                print('  ✅ OK')
        else:
            print(f'  Response: {r.text[:200]}')
    except Exception as e:
        print(f'  Exception: {e}')
    print()
