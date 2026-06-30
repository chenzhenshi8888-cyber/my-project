# -*- coding: utf-8 -*-
import requests, json

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

r = requests.get(f'https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={SECRET}')
token = r.json()['access_token']
print(f'Token: {token[:10]}...')

# Test 1: List drafts
print('\n1. 获取草稿列表...')
resp = requests.get(f'https://api.weixin.qq.com/cgi-bin/draft/batchget?access_token={token}',
    data=json.dumps({"offset":0,"count":1,"no_content":1}).encode(),
    headers={'Content-Type':'application/json'})
print(f'   {resp.json()}')

# Test 2: Try with simpler content - maybe the issue is HTML
print('\n2. 测试纯文本...')
draft = {
    "articles": [{
        "title": "测试",
        "content": "测试内容",
        "author": "呼啦啦"
    }]
}
resp = requests.post(
    f'https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}',
    data=json.dumps(draft, ensure_ascii=False).encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}
)
print(f'   {resp.json()}')
