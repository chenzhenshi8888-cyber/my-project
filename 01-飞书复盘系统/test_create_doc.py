"""
测试：创建一个全新的飞书文档
"""
import sys, json, requests
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from feishu_config import load_config, get_tenant_token

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json; charset=utf-8'}

# 尝试创建一个新文档
body = {
    "title": "测试文档_可删除"
}
resp = requests.post(
    'https://open.feishu.cn/open-apis/docx/v1/documents',
    headers=headers, json=body
)
print(f"创建文档: {resp.status_code}")
if resp.status_code == 200:
    r = resp.json()
    if r.get('code') == 0:
        doc_id = r['data']['document']['document_id']
        print(f'✅ 创建成功！document_id: {doc_id}')
        # 尝试写入内容
        body2 = {
            "children": [{
                "block_type": 2,
                "text": {"elements": [{"text_run": {"content": "这是一条测试内容"}}], "style": {}}
            }]
        }
        resp2 = requests.post(
            f'https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children',
            headers=headers, json=body2
        )
        print(f"写入内容: {resp2.status_code}")
        if resp2.status_code == 200:
            r2 = resp2.json()
            if r2.get('code') == 0:
                print('✅ 写入成功！说明docx:write权限已生效，问题在wiki文档的权限设置')
            else:
                print(f'❌ 写入失败: {r2.get("msg")}')
        else:
            print(f'❌ {resp2.text[:200]}')
    else:
        print(f'❌ 创建失败: {r.get("msg")}')
else:
    print(f'❌ HTTP {resp.status_code}: {resp.text[:200]}')
    print('说明docx:write权限确实还没审核通过')
