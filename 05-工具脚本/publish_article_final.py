# -*- coding: utf-8 -*-
"""发布公众号文章到草稿箱（含封面图）"""
import requests, json

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'
COVER_PATH = r'C:\Users\CCC\ClaudeCode\07-图片素材\封面-快乐的能力.png'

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
title = "要拥有让自己快乐的能力"
description = "你不必等到'怎样怎样'才快乐。你现在就值得快乐。"

parts = []
parts.append('<section>')
parts.append(p('你有没有发现——'))
parts.append(p('有些人什么都有，却不快乐。有些人什么都没有，却每天都笑。'))
parts.append(p('区别在哪？'))
parts.append(p('区别在于：你是否有让自己快乐的能力。'))
parts.append('</section>')
parts.append(sep())

parts.append('<section>')
parts.append(h2('01 快乐不是结果，是能力'))
parts.append(p('从小到大，没有人教过我们这件事。'))
parts.append(p('学校教我们怎么考高分。社会教我们怎么赚钱。但没有人教过我们——'))
parts.append(jq('怎么在什么都没有的时候，<br/>依然能快乐。'))
parts.append(p('我们总以为快乐是一个结果——等我做到了什么，我就快乐了。'))
parts.append(p('但那些真正快乐的人，不是因为得到了什么。'))
parts.append(p(b('而是因为他们拥有一项能力：在任何环境里，都能找到让自己快乐的理由。')))
parts.append('</section>')
parts.append(sep())

parts.append('<section>')
parts.append(h2('02 "等得到就好了" 是最毒的谎言'))
parts.append(p('我以前特别喜欢给自己许愿——'))
parts.append(p('等我考上大学就好了。等我找到工作就好了。等我结婚就好了。等我有孩子就好了……'))
parts.append(p('每一次我都以为，"好了"之后一切都会变好。'))
parts.append(p('但每一次"好了"来了，快乐顶多维持三天。'))
parts.append(p('然后我又开始找下一个"就好了"。'))
parts.append(p('直到有一天我读到《纳瓦尔宝典》里的一句话——'))
parts.append(jq('"如果认为通过改变外部世界就能获得内心平静、<br/>永久的开心、应得的幸福，<br/>那本质就是痴心妄想。"'))
parts.append(p('这句话像一盆冷水浇在我头上。'))
parts.append(p(b('不快乐的人，换什么环境都一样。')))
parts.append(p('就像不会游泳的人，换再多的游泳池也没用。'))
parts.append('</section>')
parts.append(sep())

parts.append('<section>')
parts.append(h2('03 三件事，练出让自己快乐的能力'))
parts.append(p(b('第一，删掉"等"字。')))
parts.append(p('"等我怎样怎样就好了"——这个句式是我听过最大的谎言。'))
parts.append(p('它让你把希望押在一个不确定的未来上，然后用"等待"作为借口，不去过好现在。'))
parts.append(p('想做一件事，现在就想办法让自己开心一下。不需要理由，不需要条件。'))
parts.append(p('哪怕只是喝一杯喜欢的咖啡、晒五分钟太阳、听一首老歌。'))
parts.append(jq('快乐不应该是奖励。<br/>它是你每天都可以给自己发的东西。'))
parts.append(p(b('第二，把注意力从"别人"身上拿回来。')))
parts.append(p('当你把注意力放在别人身上，你就把快乐交给了别人掌控。'))
parts.append(p('你永远在比较，永远觉得不够，永远在追，却永远追不上。'))
parts.append(p('把目光收回来。问自己：我今天有没有比昨天好一点点？'))
parts.append(p(b('第三，允许自己不快乐。')))
parts.append(p('没有人能永远快乐。不快乐，也是正常的。'))
parts.append(p('你不需要每时每刻都正能量，不需要假装一切都很好。'))
parts.append(p('允许自己不开心，允许自己偶尔摆烂，允许自己有情绪。'))
parts.append(p(b('当你不再强求自己快乐的时候，快乐反而来了。')))
parts.append('</section>')
parts.append(sep())

parts.append('<section>')
parts.append(h2('04 你的人生，是一场单机游戏'))
parts.append(p('我们独自来到这个世界，独自拥有自己的记忆。'))
parts.append(p('离开的时候，也只会带走这份记忆。'))
parts.append(p(b('你的人生，从来就不是一场需要别人认可的多人在线游戏。')))
parts.append(p('它是一场单机游戏。'))
parts.append(p('你以为你需要升级装备、打败Boss、获得别人的喝彩。'))
parts.append(p('其实你只需要问自己一个问题——'))
parts.append(jq('"如果没有任何人看见，<br/>我还会做这件事吗？"'))
parts.append(p('如果答案是"会"——那这件事，就是你应该做的事。'))
parts.append(p(b('不需要等到"怎样怎样"。现在就可以开始。')))
parts.append('</section>')
parts.append(sep())

parts.append(jq('你不必等到"怎样怎样"才快乐。<br/>你现在就值得快乐。'))

HTML = '\n'.join(parts)

# 1. Token
print('1. 获取token...')
r = requests.get(f'https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={SECRET}')
token = r.json()['access_token']
print('   OK')

# 2. Upload cover image
print('2. 上传封面图...')
with open(COVER_PATH, 'rb') as f:
    resp = requests.post(
        f'https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={token}&type=image',
        files={'media': ('cover.png', f, 'image/png')}
    )
r = resp.json()
if 'media_id' in r:
    thumb_media_id = r['media_id']
    print(f'   封面上传成功: {thumb_media_id[:20]}...')
else:
    print(f'   上传失败: {r}')
    exit(1)

# 3. Create draft
print('3. 创建草稿...')
body = {
    "articles": [{
        "title": title,
        "author": "呼啦啦",
        "digest": description,
        "content": HTML,
        "thumb_media_id": thumb_media_id,
        "need_open_comment": 1,
        "only_fans_can_comment": 0,
    }]
}
resp = requests.post(
    f'https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}',
    data=json.dumps(body, ensure_ascii=False).encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}
)
result = resp.json()
if 'media_id' in result:
    print('\n  [OK] 已发到草稿箱！')
    print('  去查看: https://mp.weixin.qq.com')
    print('  封面图:', COVER_PATH)
    print('  Media ID:', result['media_id'])
else:
    print('  失败:', json.dumps(result, ensure_ascii=False))
