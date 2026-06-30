"""
飞书记录写入 — 将今日日记追加到飞书文档
"""
import json
import requests
from feishu_config import load_config, get_tenant_token

DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'  # 日记文档的 obj_token


def get_doc_children(headers, page_token=None):
    """获取文档子block列表"""
    params = {'page_size': 50}
    if page_token:
        params['page_token'] = page_token
    resp = requests.get(
        f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children',
        headers=headers, params=params
    )
    return resp.json()


def create_text_block(text, block_type=2):
    """
    创建一个文本block
    block_type 2=正文, 3=标题1, 4=标题2, 5=标题3
    """
    block = {
        "block_type": block_type,
    }
    if block_type == 2:
        block["text"] = {
            "elements": [{"text_run": {"content": text}}],
            "style": {}
        }
    elif block_type == 3:
        block["heading1"] = {
            "elements": [{"text_run": {"content": text}}],
            "style": {}
        }
    elif block_type == 4:
        block["heading2"] = {
            "elements": [{"text_run": {"content": text}}],
            "style": {}
        }
    elif block_type == 5:
        block["heading3"] = {
            "elements": [{"text_run": {"content": text}}],
            "style": {}
        }
    return block


def append_journal_entry(headers, date_header, content_lines):
    """在文档末尾追加一条日记"""
    children = []

    # 日期标题（heading2）
    children.append(create_text_block(date_header, block_type=4))

    # 内容行
    for line in content_lines:
        if not line.strip():
            children.append(create_text_block(""))
            continue
        # 检测是否为小标题
        stripped = line.strip()
        if stripped.endswith('：') or stripped.endswith(':') or stripped in ('复盘', '灵感', '计划'):
            children.append(create_text_block(line.strip(), block_type=5))
        else:
            children.append(create_text_block(line.strip()))

    # 空一行
    children.append(create_text_block(""))

    # 批量追加
    body = {"children": children}
    resp = requests.post(
        f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children/batch_create',
        headers=headers, json=body
    )
    result = resp.json()
    if result.get('code') == 0:
        print(f"✅ 日记写入成功！共 {len(children)} 个段落")
    else:
        print(f"❌ 写入失败: {result}")
    return result


def main():
    config = load_config()
    if not config:
        return

    print("=" * 50)
    print("飞书记录写入")
    print("=" * 50)

    token = get_tenant_token(config['app_id'], config['app_secret'])
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json; charset=utf-8'
    }

    # 6月23日日记内容
    date_header = "6月23日"
    content = [
        "",
        "复盘：",
        "1.Day2口播「这个模板治好了我的瞎忙」已拍完发布",
        "2.抖音数据同步到复盘系统",
        "3.继续推AI+复盘七天计划，写了Day3口播稿",
        "灵感：",
        "以前总以为需要记住所有东西，复盘才发现，记不住才是正常的。重要的是有一个系统帮你记，而不是靠脑子。",
        "AI的价值不是替你做决定，是把数据摆在你面前，让你自己看清自己在逃避什么。",
        "计划：",
        "1.拍Day3口播：我的AI每天早上自动帮我复盘",
        "2.继续深挖对标账号，拆一条爆款视频",
        "3.每天写点什么发公众号",
    ]

    append_journal_entry(headers, date_header, content)
    print("\n记得打开飞书文档确认写入成功！")


if __name__ == '__main__':
    main()
