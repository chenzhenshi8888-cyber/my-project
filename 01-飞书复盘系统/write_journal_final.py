"""
飞书日记自动写入 — 创建专用日记文档
"""
import sys, json, requests, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from feishu_config import load_config, get_tenant_token

# 日记文档的token（如果是新建的，会保存到这里）
JOURNAL_DOC_FILE = r'C:\Users\CCC\ClaudeCode\06-数据\journal_doc_id.txt'

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json; charset=utf-8'}


def get_or_create_journal_doc():
    """获取已有日记文档，或创建新的"""
    if os.path.exists(JOURNAL_DOC_FILE):
        with open(JOURNAL_DOC_FILE, 'r') as f:
            doc_id = f.read().strip()
        # 验证文档是否存在
        resp = requests.get(
            f'https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}',
            headers=headers
        )
        if resp.status_code == 200:
            return doc_id

    # 创建新文档
    body = {"title": "每日日记（自动填写）"}
    resp = requests.post(
        'https://open.feishu.cn/open-apis/docx/v1/documents',
        headers=headers, json=body
    )
    if resp.status_code != 200:
        raise Exception("创建文档失败")

    r = resp.json()
    if r.get('code') != 0:
        raise Exception(f"创建文档失败: {r.get('msg')}")

    doc_id = r['data']['document']['document_id']
    with open(JOURNAL_DOC_FILE, 'w') as f:
        f.write(doc_id)
    print(f'已创建新日记文档: {doc_id}')
    return doc_id


def write_journal(doc_id, date_str, content_blocks):
    """写入一条日记"""
    body = {"children": content_blocks}
    resp = requests.post(
        f'https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children',
        headers=headers, json=body
    )
    if resp.status_code == 200:
        r = resp.json()
        if r.get('code') == 0:
            print(f'✅ {date_str} 日记写入成功！')
            return True
        else:
            print(f'❌ 写入失败: {r.get("msg")}')
            return False
    else:
        print(f'❌ HTTP {resp.status_code}: {resp.text[:200]}')
        return False


def main():
    doc_id = get_or_create_journal_doc()

    # 6月23日日记
    date_str = "6月23日"
    blocks = [
        {"block_type": 4, "heading2": {"elements": [{"text_run": {"content": date_str}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "复盘："}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "1.Day2口播「这个模板治好了我的瞎忙」已拍完发布"}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "2.抖音数据同步到复盘系统"}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "3.写了Day3口播稿「我的AI每天早上自动帮我复盘」"}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "灵感："}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "以前总以为需要记住所有东西，复盘才发现，记不住才是正常的。重要的是有一个系统帮你记，而不是靠脑子。"}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "AI的价值不是替你做决定，是把数据摆在你面前，让你自己看清自己在逃避什么。"}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "计划："}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "1.拍Day3口播"}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "2.拆一条爆款视频"}}], "style": {}}},
        {"block_type": 2, "text": {"elements": [{"text_run": {"content": "3.每天写点什么发公众号"}}], "style": {}}},
    ]

    write_journal(doc_id, date_str, blocks)

    doc_url = f'https://l4s19706fp.feishu.cn/docx/{doc_id}'
    print(f'\n📄 打开文档查看: {doc_url}')


if __name__ == '__main__':
    main()
