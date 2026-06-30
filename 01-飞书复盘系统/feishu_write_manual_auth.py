"""
飞书日记自动写入（OAuth手动授权版）
用法：运行后打开浏览器访问URL，授权后复制重定向URL粘回来
"""
"""
飞书日记自动写入（OAuth手动授权版）
用法：运行后打开浏览器访问URL，授权后复制重定向URL粘回来
"""
import json, requests, sys, time, os, urllib.parse
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

APP_ID = 'YOUR_FEISHU_APP_ID'
APP_SECRET = 'YOUR_FEISHU_APP_SECRET'
REDIRECT_URI = 'http://127.0.0.1:9999/callback'
CREDENTIALS_FILE = r'C:\Users\CCC\feishu_user_token.json'
DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'


def save_token(token, refresh_token, expires_in):
    with open(CREDENTIALS_FILE, 'w') as f:
        json.dump({
            'access_token': token,
            'refresh_token': refresh_token,
            'expire_time': time.time() + expires_in,
        }, f)


def write_journal(token):
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json; charset=utf-8'
    }
    content_blocks = [
        {"block_type": 4, "heading2": {"elements": [{"text_run": {"content": "6月23日"}}], "style": {}}},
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
    body = {"children": content_blocks}
    resp = requests.post(
        f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children',
        headers=headers, json=body
    )
    if resp.status_code == 200:
        result = resp.json()
        if result.get('code') == 0:
            print('\n✅ 6月23日日记写入飞书成功！')
        else:
            print(f'\n❌ 写入失败: {result.get("msg")}')
    else:
        print(f'\n❌ HTTP {resp.status_code}: {resp.text[:200]}')


def main():
    # 检查缓存的token
    if os.path.exists(CREDENTIALS_FILE):
        with open(CREDENTIALS_FILE, 'r') as f:
            saved = json.load(f)
        expire_time = saved.get('expire_time', 0)
        if time.time() < expire_time - 300:
            print('使用缓存token...')
            write_journal(saved['access_token'])
            return
        refresh_token = saved.get('refresh_token', '')
        if refresh_token:
            resp = requests.post(
                'https://open.feishu.cn/open-apis/authen/v1/oidc/refresh_access_token',
                json={'grant_type': 'refresh_token', 'refresh_token': refresh_token,
                      'client_id': APP_ID, 'client_secret': APP_SECRET}
            )
            data = resp.json()
            if data.get('code') == 0:
                print('Token已刷新')
                token = data['data']['access_token']
                save_token(token, data['data']['refresh_token'], data['data']['expires_in'])
                write_journal(token)
                return

    # 没有缓存token，走OAuth
    auth_url = (
        'https://open.feishu.cn/open-apis/authen/v1/authorize'
        f'?app_id={APP_ID}&redirect_uri={REDIRECT_URI}&scope=user_access'
    )

    print('=' * 60)
    print('请打开下面这个链接，在浏览器中扫码授权：')
    print()
    print(auth_url)
    print()
    print('授权后会跳转到一个空白页面，把那个页面的完整URL复制回来')
    print('粘贴到这里，我帮你提取授权码')
    print('=' * 60)

    redirect_url = input('\n完整URL: ').strip()
    parsed = urllib.parse.urlparse(redirect_url)
    params = urllib.parse.parse_qs(parsed.query)
    code = params.get('code', [None])[0]

    if not code:
        print('❌ 未找到授权码，请确认复制了完整的URL')
        return

    resp = requests.post(
        'https://open.feishu.cn/open-apis/authen/v1/oidc/access_token',
        json={'grant_type': 'authorization_code', 'code': code,
              'client_id': APP_ID, 'client_secret': APP_SECRET}
    )
    data = resp.json()
    if data.get('code') != 0:
        print(f'❌ 获取token失败: {data}')
        return

    token = data['data']['access_token']
    save_token(token, data['data']['refresh_token'], data['data']['expires_in'])
    print('✅ 授权成功！')
    write_journal(token)


if __name__ == '__main__':
    main()
