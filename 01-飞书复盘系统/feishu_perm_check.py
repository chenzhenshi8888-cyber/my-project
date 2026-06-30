"""
尝试用wiki API更新文档内容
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
WIKI_TOKEN = 'QrAHwAZFYiaH81kFgOlc7aW4nlV'

# 1. 先检查权限范围 - 获取用户信息
resp = requests.get(
    'https://open.feishu.cn/open-apis/user/v1/applicant/168',
    headers=headers
)
print(f"权限检查: {resp.status_code}")

# 2. 检查文档本身的信息
resp = requests.get(
    f'https://open.feishu.cn/open-apis/drive/v1/files/{DOC_TOKEN}',
    headers=headers
)
print(f"文件信息: {resp.status_code}")
if resp.text.startswith('{'):
    data = resp.json()
    print(json.dumps(data, ensure_ascii=False, indent=2)[:500])

# 3. 检查wiki空间权限
resp = requests.get(
    f'https://open.feishu.cn/open-apis/wiki/v2/spaces/get_node?token={WIKI_TOKEN}',
    headers=headers
)
print(f"\nWiki节点: {resp.status_code}")
if resp.text.startswith('{'):
    data = resp.json()
    print(json.dumps(data, ensure_ascii=False, indent=2)[:500])
