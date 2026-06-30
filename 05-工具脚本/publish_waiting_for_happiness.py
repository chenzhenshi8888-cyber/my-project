"""
公众号发布 — 等得到这个东西我就快乐了
"""
import requests, json, os

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

BODY_FONT = '17px'
BODY_COLOR = '#3F3F3F'
LINE_HEIGHT = '1.85'
SIDE_PAD = '10px'
H2_SIZE = '20px'
H2_COLOR = '#1A6B3A'
ACCENT = '#B8753E'
DARK = '#333333'
GRAY = '#888888'
QUOTE_BG = '#F9F6F0'
BORDER_COLOR = '#E8E0D5'

def p_style(extra=''):
    return 'font-size:' + BODY_FONT + ';color:' + BODY_COLOR + ';line-height:' + LINE_HEIGHT + ';letter-spacing:0.5px;margin-bottom:16px;padding:0 ' + SIDE_PAD + ';' + extra

def h2_style():
    return 'font-size:' + H2_SIZE + ';font-weight:bold;color:' + H2_COLOR + ';margin:28px ' + SIDE_PAD + ' 10px;padding-left:12px;border-left:4px solid ' + H2_COLOR + ';line-height:1.4;'

def quote_style():
    return 'background:' + QUOTE_BG + ';border-radius:8px;padding:22px 24px;margin:24px ' + SIDE_PAD + ';text-align:center;font-size:18px;color:' + ACCENT + ';font-weight:bold;line-height:1.9;letter-spacing:1px;'

def pp(text):
    return '<p style="' + p_style() + '">' + text + '</p>'

def h2(text):
    return '<h2 style="' + h2_style() + '">' + text + '</h2>'

def jinqu(text):
    return '<p style="' + quote_style() + '">' + text + '</p>'

def bold(text):
    return '<strong style="color:' + ACCENT + ';font-weight:bold;">' + text + '</strong>'


# === 1. Token ===
print('1. Getting token...')
r = requests.get('https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid=' + APPID + '&secret=' + SECRET)
token = r.json()['access_token']
print('   OK')

# === 2. Build HTML ===
TITLE = '等得到这个东西，我就快乐了——这句话骗了我很多年'

parts = []

parts.append('<section style="margin-bottom:10px;">')
parts.append('<p style="' + p_style('text-align:center;color:' + GRAY + ';font-size:14px;margin-bottom:24px;') + '">关于快乐这件事，你可能一直搞错了方向</p>')
parts.append('</section>')

# === 钩子 ===
parts.append('<section>')
parts.append(jinqu('"如果认为通过改变外部世界<br/>就能获得内心平静、永久的开心、<br/>应得的幸福，<br/>那本质就是痴心妄想。"<br/><span style="font-size:14px;color:#aaa;">——纳瓦尔</span>'))
parts.append(pp('就这么一句话，我看了好几遍。'))
parts.append(pp('因为它把我骗了自己很多年的那层窗户纸，捅破了。'))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# === 01 ===
parts.append('<section>')
parts.append(h2('01 我骗了自己很多年'))
parts.append(pp('我以前就是这样的人。'))
parts.append(pp('从小到大，一直在给自己许愿——'))
parts.append(pp('等我考上就好了，等工作稳定就好了，等结婚就好了，等有了孩子就好了。'))
parts.append(pp('每一个"等到了"的节点，我以为自己终于可以松一口气了。'))
parts.append(pp('可是没有。快乐没有来，焦虑没有走。'))
parts.append(pp('所以我又继续许下一个愿，继续等。'))
parts.append(pp('直到读到那段话，我才突然发现——'))
parts.append(pp(bold('我所有的不快乐，都来自于同一个模式：我在等别人给我快乐，等环境变好让我快乐，等"某件事"完成了把我带到快乐。')))
parts.append(pp('但我从来没想过——'))
parts.append(pp(bold('如果我自己就是一个不快乐的人，那我在任何环境、跟任何人相处，都不会快乐。')))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# === 02 ===
parts.append('<section>')
parts.append(h2('02 你以为是环境的问题，其实是你自己的问题'))
parts.append(pp('这句话听起来很扎心，但它是真的。'))
parts.append(pp('一个人内心是乱的，就算把他放到马尔代夫的海滩上，他焦虑的还是工作群里那条消息。'))
parts.append(pp('一个人内心是平静的，哪怕在加班，他也能在该做事的时候做事，该休息的时候休息。'))
parts.append(pp('我曾经以为，只要换一个环境、多赚一点钱、找到一个懂我的人，所有问题都会迎刃而解。'))
parts.append(pp('但这些年我发现——那些我以为"解决了就会好"的问题，解决了之后，新的问题马上就来了。'))
parts.append(pp(bold('因为问题出在我自己身上。是我看问题的方式错了。是我一直在向外求。')))
parts.append(pp('外面的东西，永远填不满里面那个洞。'))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# === 03 ===
parts.append('<section>')
parts.append(h2('03 人生的真相：你是一个人在玩单机游戏'))
parts.append(pp('我以前总害怕一个人。'))
parts.append(pp('害怕没人理解我，害怕没人支持我，害怕自己要独自面对所有困难。'))
parts.append(pp('但有一天我突然想明白了一件事——'))
parts.append(pp(bold('我们独自来到这个世界，走的时候也只能带走自己的记忆。从生到死，真正陪你走完全程的，只有你自己。')))
parts.append(pp('每个人都是一个独立存在的个体，我们的人生就是一场单机游戏。'))
parts.append(pp('知道这个事实之后，我反而不怕了。'))
parts.append(pp(bold('因为我不需要等别人来救我，也不需要等环境变好了才开始生活。我的快乐是我自己的事，跟外面没关系。')))
parts.append(pp('没人能给你快乐，也没人能拿走你的快乐——除非你允许。'))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# === 04 ===
parts.append('<section>')
parts.append(h2('04 从今天起，只关注自己'))
parts.append(pp('这句话听起来有点自私，但我最近最大的一个改变就是——'))
parts.append(pp(bold('把所有注意力从外面收回来，放在自己身上。')))
parts.append(pp('不再去想"为什么他不理解我"，而是想"我怎么表达才能让自己舒服"。'))
parts.append(pp('不再去等"等这件事结束我就好了"，而是问自己"现在的我能做什么让自己好一点"。'))
parts.append(pp('我还在练习，还没有完全做到。'))
parts.append(pp(bold('但至少我不再等了。')))
parts.append('</section>')

parts.append(jinqu('等，是最大的骗局。<br/>不是等到了才会快乐，<br/>是你先快乐了，才能等到你想要的。'))

parts.append('<p style="text-align:center;margin:40px 0 20px;color:' + GRAY + ';font-size:14px;letter-spacing:2px;">共 勉</p>')
parts.append('<p style="text-align:center;color:#CCCCCC;font-size:12px;">— END —</p>')

HTML = '\n'.join(parts)

# === 3. Create draft ===
print('3. Creating draft...')
thumb = '6ufEzSKl1hzaIE6NlkMAMX2pSNZL9F1477dZmZu2zKgkD5d0NJMCLdeGQfFPP4qj'

body = {'articles': [{'title': TITLE, 'content': HTML, 'thumb_media_id': thumb}]}
body_str = json.dumps(body, ensure_ascii=False)

resp = requests.post(
    'https://api.weixin.qq.com/cgi-bin/draft/add?access_token=' + token,
    data=body_str.encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}
)
result = resp.json()

if 'media_id' in result:
    print('\n' + '=' * 60)
    print('  ✅ 草稿创建成功！')
    print('  Media ID:', result['media_id'])
    print('  去草稿箱查看: https://mp.weixin.qq.com')
    print('=' * 60)
else:
    print('  ❌ 失败:', result.get('errmsg'), '(code: ' + str(result.get('errcode')) + ')')
