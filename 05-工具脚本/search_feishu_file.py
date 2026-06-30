"""搜索飞书文件"""
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, r'C:\Users\CCC\ClaudeCode\01-飞书复盘系统')
from feishu_config import load_config, get_tenant_token
import requests

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {'Authorization': f'Bearer {token}'}

found = []
all_names = []

# 获取所有文件（多翻几页）
page_token = None
while True:
    params = {'page_size': 100, 'order_by': 'EditedTime', 'direction': 'DESC'}
    if page_token:
        params['page_token'] = page_token
    resp = requests.get('https://open.feishu.cn/open-apis/drive/v1/files', headers=headers, params=params)
    d = resp.json()
    files = d.get('data', {}).get('files', [])
    for f in files:
        all_names.append(f['name'])
        if '瞎忙' in f['name'] or ('2026' in f['name'] and '6.22' in f['name']):
            found.append(f)
    if not d.get('data', {}).get('has_more'):
        break
    page_token = d.get('data', {}).get('page_token')

if found:
    print('=== 找到匹配的文件 ===')
    for f in found:
        print(f"  名称: {f['name']}")
        print(f"  类型: {f['type']}")
        print(f"  URL:  {f.get('url','')}")
        print()
else:
    print('=== 未找到"每天瞎忙"文件 ===')

print('=== 所有文件列表 ===')
for n in sorted(set(all_names)):
    print(f'  {n}')
print(f'共 {len(set(all_names))} 个文件')
