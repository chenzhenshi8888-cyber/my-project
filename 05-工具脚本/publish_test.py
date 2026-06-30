# -*- coding: utf-8 -*-
import requests, json

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

r = requests.get(f'https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={SECRET}')
token = r.json()['access_token']
print(f'Token OK')

# Test with simplest possible content
draft = {
    "articles": [{
        "title": "测试文章",
        "content": "<p>测试内容</p>"
    }]
}
resp = requests.post(
    f'https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}',
    data=json.dumps(draft, ensure_ascii=False).encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}
)
print(resp.json())
