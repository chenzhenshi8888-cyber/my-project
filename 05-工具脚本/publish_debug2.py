# -*- coding: utf-8 -*-
import requests, json

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

r = requests.get(f'https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={SECRET}')
token = r.json()['access_token']
print(f'Token OK')

# Test: Try getting draft count to verify token works
print('\n1. 获取草稿总数...')
resp = requests.post(
    f'https://api.weixin.qq.com/cgi-bin/draft/count?access_token={token}',
    headers={'Content-Type': 'application/json'}
)
print(f'   {resp.json() if resp.text else "empty"}')

# Test: Try with proper HTML and digest
print('\n2. 测试完整文章...')
draft = {
    "articles": [{
        "title": "测试文章标题",
        "author": "呼啦啦",
        "digest": "这是一篇测试文章的内容摘要",
        "content": "<section><p>这是文章正文内容。</p><p>第二段内容。</p></section>",
        "need_open_comment": 1,
        "only_fans_can_comment": 0,
    }]
}
resp = requests.post(
    f'https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}',
    data=json.dumps(draft, ensure_ascii=False).encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}
)
print(f'   {resp.json()}')
