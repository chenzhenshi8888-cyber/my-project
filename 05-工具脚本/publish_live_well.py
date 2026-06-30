"""
公众号发布 — 自己活好了，你的生活才会变好
"""
import requests, json, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

BODY_FONT = '17px'
BODY_COLOR = '#3F3F3F'
LINE_HEIGHT = '1.85'
SIDE_PAD = '10px'
H2_SIZE = '20px'
H2_COLOR = '#1A6B3A'
ACCENT = '#B8753E'
GRAY = '#888888'
QUOTE_BG = '#F9F6F0'
BORDER_COLOR = '#E8E0D5'

def p_style(extra=''):
    return 'font-size:' + BODY_FONT + ';color:' + BODY_COLOR + ';line-height:' + LINE_HEIGHT + ';letter-spacing:0.5px;margin-bottom:16px;padding:0 ' + SIDE_PAD + ';' + extra

def h2_style():
    return 'font-size:' + H2_SIZE + ';font-weight:bold;color:' + H2_COLOR + ';margin:28px ' + SIDE_PAD + ' 10px;padding-left:12px;border-left:4px solid ' + H2_COLOR + ';line-height:1.4;'

def quote_style():
    return 'background:' + QUOTE_BG + ';border-radius:8px;padding:22px 24px;margin:24px ' + SIDE_PAD + ';text-align:center;font-size:18px;color:' + ACCENT + ';font-weight:bold;line-height:1.9;letter-spacing:1px;'

def box_style():
    return 'background:#F5F5F5;border-radius:8px;padding:20px 24px;margin:20px ' + SIDE_PAD + ';font-size:15px;color:#555;line-height:1.8;'

def pp(text):
    return '<p style="' + p_style() + '">' + text + '</p>'

def h2(text):
    return '<h2 style="' + h2_style() + '">' + text + '</h2>'

def jinqu(text):
    return '<p style="' + quote_style() + '">' + text + '</p>'

def bold(text):
    return '<strong style="color:' + ACCENT + ';font-weight:bold;">' + text + '</strong>'

def box(text):
    return '<div style="' + box_style() + '">' + text + '</div>'


# === 1. Token ===
print('1. Getting token...')
r = requests.get('https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid=' + APPID + '&secret=' + SECRET)
token = r.json()['access_token']
print('   OK')

# === 2. Upload cover image ===
def upload(path):
    if not os.path.exists(path): return None
    with open(path, 'rb') as f:
        resp = requests.post(
            'https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token=' + token,
            files={'media': (os.path.basename(path), f, 'image/png')}
        )
    url = resp.json().get('url')
    print('   ' + ('OK' if url else 'FAIL') + ' ' + os.path.basename(path))
    return url

print('2. Skipping cover upload (no image file, add in WeChat editor)')
cover_url = None

# === 3. Build HTML ===
TITLE = '自己活好了，你的生活才会变好'

parts = []

parts.append('<section>')
parts.append(jinqu('你有没有发现一个规律——<br/>那些过得越来越好的人，<br/>不是运气好，<br/>是他们自己先变好了。'))
parts.append('</section>')

# ====== 01 ======
parts.append('<section>')
parts.append(h2('01 一个扎心的事实：你过不好，是因为你一直在等'))
parts.append(pp('我们先做一个小测试。'))
parts.append(pp('以下这几句话，你对自己说过几句——'))

parts.append(box(
    '1. "等忙完这阵就好了"<br/>'
    '2. "等换了工作就好了"<br/>'
    '3. "等有了钱就好了"<br/>'
    '4. "等遇到对的人就好了"<br/>'
    '5. "等孩子大了就好了"'
))

parts.append(pp('如果说过3句以上，那你跟我一样，陷入了一个巨大的思维陷阱。'))
parts.append(pp('这个陷阱叫：' + bold('"外部决定论"——你认为你的快乐、你的状态、你的人生质量，取决于外部条件。')))
parts.append(pp('一旦你相信了这个逻辑，你这辈子都不可能真正过好。'))
parts.append(pp('因为外部条件永远不会完美。等你以为"到了"那个节点，你会发现新的问题又冒出来了。你永远在追，永远追不上。'))
parts.append(pp('真相是——' + bold('不是你等到了才会好，是你先好了，你等到的东西才有意义。')))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# ====== 02 ======
parts.append('<section>')
parts.append(h2('02 什么叫"自己活好了"？'))
parts.append(pp('"自己活好了"不是有钱、不是变美、不是有房有车。'))
parts.append(pp(bold('自己活好了，是三件事：')))
parts.append(box(
    bold('① 你的情绪不受外界摆布。') + '<br/>'
    '别人说你一句不好的话，你能消化，不会难受一整天。<br/><br/>'
    + bold('② 你的生活有基本秩序。') + '<br/>'
    '每天几点睡、几点起、吃什么、做什么，你心里有数，不是乱糟糟的。<br/><br/>'
    + bold('③ 你有一个持续在做的事。') + '<br/>'
    '不管大小，你每天都在推进一件事，哪怕只是写100个字、跑10分钟步。'
))
parts.append(pp('这三件事，都不需要钱，不需要等，不需要别人配合。'))
parts.append(pp(bold('你现在就能做。')))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# ====== 03 ======
parts.append('<section>')
parts.append(h2('03 实操：怎么让自己活好？三个动作'))
parts.append(h2_style())  # dummy

parts.append(pp(bold('动作一：每天做一件"完成"的事，而不是"学习"的事')))
parts.append(pp('大部分人焦虑的根源：学了很多，什么都没做完。'))
parts.append(pp('你今天学了一个新工具、看了10篇干货、收藏了5篇文章——但你没有做出一件可以交付的东西。'))
parts.append(pp(bold('你的大脑不会因为你"学了什么"而奖励你，它只会因为你"做完了什么"而给你正反馈。')))
parts.append(pp('所以从今天开始，每天只问自己一个问题——"我今天做完了什么？"哪怕只是整理了一个文件夹、发了一条朋友圈、写了一页日记。'))
parts.append(pp(bold('完成感，是治愈焦虑最好的药。')))

parts.append(pp(bold('动作二：把注意力从别人身上拿回来')))
parts.append(pp('你刷朋友圈看到别人又去哪玩了、又赚了多少钱、又取得了什么成就。然后你焦虑了，觉得自己不行。'))
parts.append(pp('但你想过没有——别人的生活跟你有什么关系？'))
parts.append(pp(bold('你花在别人身上的每一分钟注意力，都是从你自己身上偷走的。')))
parts.append(pp('我最近做了一个实验：连续7天不刷朋友圈、不刷短视频。结果发现——我的焦虑少了至少一半。因为我没时间看别人怎么样了。'))
parts.append(pp('建议你也试试。哪怕只是1天。'))

parts.append(pp(bold('动作三：建立你的"最小秩序"')))

parts.append(box(
    '早起第一件事：不要看手机。先喝一杯水，站5分钟。<br/><br/>'
    '每天固定一个时间做同一件事：早上写日记、午休散步、晚上看书10分钟。<br/><br/>'
    '每周做一次清理：清理手机相册、清理收藏夹、清理脑子里乱七八糟的想法（写下来）。'
))

parts.append(pp('这三个动作看起来很小。但你知道小动作的力量在哪里吗？'))
parts.append(pp(bold('它们告诉你一件事：你可以控制你的生活。')))
parts.append(pp('当你失去了对生活的控制感，你才会焦虑。而最小秩序，就是在告诉你——你还有能力掌控一些东西。'))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# ====== 04 ======
parts.append('<section>')
parts.append(h2('04 自己活好了，你的世界才会变好'))
parts.append(pp('我以前总以为，等我把身边那些烦心事都解决了，我就能安心去做自己的事了。'))
parts.append(pp('后来我发现这个顺序搞反了。'))
parts.append(pp(bold('是你先把自己活好了，那些烦心事才不再烦你。')))
parts.append(pp('因为同样一件事，不同状态的人去面对，结果是完全不同的。'))
parts.append(pp('你状态好的时候，被人说一句，你笑一笑就过去了。你状态差的时候，被人说一句，你崩溃一整天。'))
parts.append(pp('问题是一样的。不一样的是你。'))
parts.append(pp(bold('所以不要再去追那些外部的东西了。先把你自己的状态搞起来。')))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:30px 0;color:' + BORDER_COLOR + ';font-size:12px;letter-spacing:8px;">· · ·</p>')

# ====== 结尾 ======
parts.append('<section>')
parts.append(jinqu('你不需要等一切变好了才开始生活。<br/>你要先开始生活，一切才会变好。'))
parts.append(pp('从今天起，每天问自己三个问题：'))
parts.append(box(
    bold('1. 今天我做完了什么？') + '<br/>'
    + bold('2. 我今天有没有把注意力放在自己身上？') + '<br/>'
    + bold('3. 我有没有做一件让我感觉"我在掌控生活"的事？')
))
parts.append(pp('不需要完美。不需要一步到位。'))
parts.append(pp(bold('只需要开始。')))
parts.append('</section>')

parts.append('<p style="text-align:center;margin:40px 0 20px;color:' + GRAY + ';font-size:14px;letter-spacing:2px;">共 勉</p>')
parts.append('<p style="text-align:center;color:#CCCCCC;font-size:12px;">— END —</p>')

HTML = '\n'.join(parts)

# === 4. Upload image + Create draft ===
print('3. Creating draft...')

if cover_url:
    # 用上传的图片URL替换封面
    TITLE_HTML = '<p style="text-align:center;"><img src="' + cover_url + '" style="max-width:100%;width:100%;border-radius:8px;display:block;margin:0 auto 20px;" /></p>'
    HTML = TITLE_HTML + '\n' + HTML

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
    print('  \n' + '=' * 50)
    print('  [OK] Draft created')
    print('  Media ID:', result['media_id'])
    print('  Go check: https://mp.weixin.qq.com')
    print('=' * 50)
else:
    print('  FAIL:', json.dumps(result, ensure_ascii=False))
