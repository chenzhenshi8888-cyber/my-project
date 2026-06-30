"""
检查飞书 docx:write 权限是否审核通过
"""
import sys, json, requests
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from feishu_config import load_config, get_tenant_token

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json; charset=utf-8'}

DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'

body = {
    "children": [{
        "block_type": 2,
        "text": {
            "elements": [{"text_run": {"content": "test_permission_check"}}],
            "style": {}
        }
    }]
}

resp = requests.post(
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children',
    headers=headers, json=body
)

if resp.status_code == 200:
    result = resp.json()
    if result.get('code') == 0:
        print('PASS: 审核通过！可以写入飞书日记了')
    else:
        print(f'FAIL: {result.get("msg")}')
else:
    print(f'FAIL: 状态码 {resp.status_code}')
    if resp.text.startswith('{'):
        d = resp.json()
        print(f'错误码: {d.get("code")}, 信息: {d.get("msg")}')
    else:
        print(f'响应: {resp.text[:100]}')
    print('说明审核还没通过，继续等待')
