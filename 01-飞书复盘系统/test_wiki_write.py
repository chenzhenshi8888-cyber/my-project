"""测试写入原wiki文档"""
import sys, json, requests
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from feishu_config import load_config, get_tenant_token

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json; charset=utf-8'}

DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'
body = {"children": [{"block_type": 2, "text": {"elements": [{"text_run": {"content": "测试写入原wiki文档"}}], "style": {}}}]}
resp = requests.post(f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children', headers=headers, json=body)

if resp.status_code == 200:
    r = resp.json()
    if r.get('code') == 0:
        print('SUCCESS: 可以写入原wiki文档了！')
    else:
        print(f'FAIL: {r.get("msg")}')
else:
    print(f'FAIL: HTTP {resp.status_code}')
    if resp.text.startswith('{'):
        d = resp.json()
        print(f'  code={d.get("code")} msg={d.get("msg")}')
