# -*- coding: utf-8 -*-
"""发布公众号文章到草稿箱"""
import requests, json, os

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

# 样式
BODY = 'font-size:17px;color:#3F3F3F;line-height:1.85;letter-spacing:0.5px;margin-bottom:16px;padding:0 10px;'
H2 = 'font-size:20px;font-weight:bold;color:#1A6B3A;margin:28px 10px 10px;padding-left:12px;border-left:4px solid #1A6B3A;line-height:1.4;'
QUOTE = 'background:#F9F6F0;border-radius:8px;padding:22px 24px;margin:24px 10px;text-align:center;font-size:18px;color:#B8753E;font-weight:bold;line-height:1.9;letter-spacing:1px;'
ACCENT = '#B8753E'
SEP = 'text-align:center;margin:30px 0;color:#E8E0D5;font-size:12px;letter-spacing:8px;'

def p(t): return '<p style="'+BODY+'">'+t+'</p>'
def h2(t): return '<h2 style="'+H2+'">'+t+'</h2>'
def jq(t): return '<p style="'+QUOTE+'">'+t+'</p>'
def b(t): return '<strong style="color:'+ACCENT+';font-weight:bold;">'+t+'</strong>'
def sep(): return '<p style="'+SEP+'">· · ·</p>'

# 文章内容
title = "每天瞎忙的人，你不是懒，你是在假装努力"

parts = []

parts.append('<section>')
parts.append(p('你有没有过这种感觉——'))
parts.append(p('每天很忙、很努力，从早到晚没停过，但晚上躺下来一想：今天到底做成了什么？说不上来。'))
parts.append(p('我曾经以为这是"还不够努力"的信号，于是第二天更拼。结果呢？更忙了，更累了，结果还是那样。'))
parts.append(p('后来我发现一个扎心的真相：'))
parts.append(jq('你不是懒，<br/>你是在假装努力。'))
parts.append('</section>')

parts.append(sep())

# 01
parts.append('<section>')
parts.append(h2('01 你一直在做低风险的事'))
parts.append(p('你一天的流程是不是这样？'))
parts.append(p('早上打开电脑，先刷一遍资讯。然后学点新东西——装个工具、看篇干货、收藏一篇"以后再看"的文章。忙到下班，觉得自己今天很充实。'))
parts.append(p('但一个月后回头看：你收藏的干货一篇没打开，装的工具就用了一次。'))
parts.append(p(b('你一直在做低风险的事，不敢做高风险的事。')))
parts.append(p('学东西是安全的——学不完，就永远不用面对"我到底行不行"。真正做完一件事是危险的——做完了，是骡子是马就出来了。'))
parts.append(p(b('你下意识选了安全的那个。')))
parts.append('</section>')

parts.append(sep())

# 02
parts.append('<section>')
parts.append(h2('02 别把学AI当成逃避的出口'))
parts.append(p('这段时间很多人拼命学AI，包括我在内。'))
parts.append(p('装各种工具、搭工作流、学提示词——十八般兵器全拉满。觉得自己终于上车了，焦虑少了一点。'))
parts.append(p('但用了一段时间后你会发现——'))
parts.append(p(b('好像也没怎么样。')))
parts.append(p('该干的活一点没少，该想的问题还是想不明白。你只是把原来用手干的事，换成了用AI干。效率上去了，方向呢？还是模糊的。'))
parts.append(p('AI能帮你把一句话扩写成十句，但不能替你想出那一句话。'))
parts.append(p('就像你买了一整套顶级厨具——锅好、刀快、火猛。打开冰箱，空的。'))
parts.append(jq('你没买菜。'))
parts.append(p('没有自己的内容、自己的判断、自己的经验积累，再好的AI也给不了你。'))
parts.append('</section>')

parts.append(sep())

# 03
parts.append('<section>')
parts.append(h2('03 先有自己的东西，再让AI放大'))
parts.append(p('有句话说得特别好：'))
parts.append(p(b('普通人赚钱的方法，就是给别人提供价值，没有其他方法。')))
parts.append(p('你踩过一个坑，把这个经验告诉别人，让别人别踩——这是价值。'))
parts.append(p('你摸索出一个方法，把它整理成步骤，让别人照着做——这是价值。'))
parts.append(p('你做过一个项目，把过程分享出来，让别人少走弯路——这是价值。'))
parts.append(p(b('问题不是你没有什么价值，是你从来没把这些东西整理过。')))
parts.append('</section>')

parts.append(sep())

# 04
parts.append('<section>')
parts.append(h2('04 今天就可以做的一件事'))
parts.append(p('别学新工具了。'))
parts.append(p('先想清楚：你有什么，你会什么，你踩过什么坑。把这些先写下来。'))
parts.append(p('然后再问AI：帮我把它变得更好。'))
parts.append('</section>')

# 结尾金句
parts.append('')
parts.append(jq('工具从来不缺。<br/>缺的是你敢不敢先把自己的东西拿出来，<br/>再让它帮你放大。'))

body_html = ''.join(parts)

# 获取token
print('1. 获取token...')
r = requests.get(f'https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={SECRET}')
token = r.json().get('access_token')
if not token:
    print(f"  失败: {r.json()}")
    exit(1)
print(f'  OK')

# 创建草稿
print('2. 创建草稿...')
draft = {
    "articles": [
        {
            "title": title,
            "author": "呼啦啦",
            "content": body_html,
            "need_open_comment": 1,
            "only_fans_can_comment": 0,
        }
    ]
}
resp = requests.post(
    f'https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}',
    json.dumps(draft, ensure_ascii=False).encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}
)
r = resp.json()
if r.get('media_id'):
    print(f'  已发到草稿箱！media_id: {r["media_id"]}')
else:
    print(f'  失败: {r}')
