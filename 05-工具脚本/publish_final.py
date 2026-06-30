"""
Publish wechat article
"""
import requests, json, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

S = {
    'body': 'font-size:17px;color:#3F3F3F;line-height:1.85;letter-spacing:0.5px;margin-bottom:16px;padding:0 10px;',
    'h2': 'font-size:20px;font-weight:bold;color:#1A6B3A;margin:28px 10px 10px;padding-left:12px;border-left:4px solid #1A6B3A;line-height:1.4;',
    'jq': 'background:#F9F6F0;border-radius:8px;padding:22px 24px;margin:24px 10px;text-align:center;font-size:18px;color:#B8753E;font-weight:bold;line-height:1.9;letter-spacing:1px;',
    'bx': 'background:#F5F5F5;border-radius:8px;padding:20px 24px;margin:20px 10px;font-size:15px;color:#555;line-height:1.8;',
}

def pp(t): return '<p style="' + S['body'] + '">' + t + '</p>'
def h2(t): return '<h2 style="' + S['h2'] + '">' + t + '</h2>'
def jq(t): return '<p style="' + S['jq'] + '">' + t + '</p>'
def bx(children): return '<div style="' + S['bx'] + '">' + children + '</div>'
def b(t): return '<strong style="color:#B8753E;font-weight:bold;">' + t + '</strong>'

dot = '<p style="text-align:center;margin:30px 0;color:#E8E0D5;font-size:12px;letter-spacing:8px;">. . .</p>'

print('1. Token...')
r = requests.get('https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid=' + APPID + '&secret=' + SECRET)
token = r.json()['access_token']
print('  OK')

# Cover
cover_url = None
cover_path = r'C:\Users\CCC\cover.png'
if os.path.exists(cover_path):
    with open(cover_path, 'rb') as f:
        resp = requests.post('https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token=' + token, files={'media': ('cover.png', f, 'image/png')})
        cover_url = resp.json().get('url')
        print('  Cover OK' if cover_url else '  Cover FAIL')

TITLE = '等得到这个东西，我就快乐了——这句话骗了我很多年'

parts = []
parts.append(jq('"如果认为通过改变外部世界就能获得内心平静、永久的开心、应得的幸福，那本质就是痴心妄想。"'))
parts.append(pp('这句话像一把刀，把我骗了自己很多年的那层窗户纸直接捅破了。'))
parts.append(pp('我曾经以为，只要我等到了——等换了工作，等赚了钱，等遇到了对的人——一切都会好起来。'))
parts.append(pp('但事实是：每当我"等到了"，快乐只持续了几天，新的焦虑马上补位。然后我继续许下一个愿望，继续等。'))
parts.append(pp(b('这个循环，我走了十几年才走出来。今天我想把走出来的人方法和背后的道理，一次性说清楚。')))
parts.append(dot)

parts.append(h2('01 为什么你一直在"等"？'))
parts.append(pp('先别急着自责。你不是懒，也不是不努力。'))
parts.append(pp(b('你之所以一直在"等"，是因为你把快乐的权利交给了外部。')))
parts.append(pp('这是人的本能——外部世界更容易被当作借口。业绩不好，是大环境的问题。感情不顺，是对方的问题。状态差，是工作太忙的问题。'))
parts.append(pp('把所有问题归因于外部，你就不用面对一个更扎心的事实：' + b('"问题可能出在我自己身上。"')))
parts.append(pp('接受这个事实很痛。但只有接受了，你才能真正开始改变。'))

test_box = bx(
    b('做一个简单的小测试：') + '<br/><br/>' +
    '回想一下最近让你不开心的一件事情。<br/><br/>' +
    '问自己：这件事里，有多少是我能控制的？<br/>' +
    '如果答案是"很少"或"没有"，那你大概率是在用别人的错误惩罚自己。<br/><br/>' +
    b('解决方法：') + '把注意力收回到你能控制的事情上。哪怕只是控制你今天吃什么、几点睡。'
)
parts.append(test_box)
parts.append(dot)

parts.append(h2('02 "等到了"之后，为什么还是不快乐？'))
parts.append(pp('我观察过一个很有意思的现象：人在追求目标的时候是最兴奋的。一旦目标达成了，兴奋感会迅速消退。'))
parts.append(pp('心理学上叫' + b('"享乐适应"') + '——无论发生多好的事，人的幸福感最终都会回到一个基准线。'))
parts.append(pp('中了彩票的人，一年后幸福感和没中之前差不多。升职加薪的人，三个月后就适应了。'))
parts.append(pp(b('所以问题的关键不是"得到了什么"，而是"你的基准线在哪里"。')))
parts.append(pp('如果你的基准线是"不快乐"，那你得到什么都会回到不快乐。'))
parts.append(pp(b('真正的解法不是去追逐外部目标，而是提高你的幸福基准线。')))

box2 = bx(
    b('提高幸福基准线的3个方法：') + '<br/><br/>' +
    b('1. 每天记录3件好事。') + '<br/>' +
    '很小的事都行——喝到一杯好咖啡、路上看到一朵花。坚持7天，你的大脑会开始主动寻找好事。<br/><br/>' +
    b('2. 减少信息输入。') + '<br/>' +
    '每天刷手机的时间砍掉一半。别人的生活看多了，你的基准线会被拉高到不切实际的水平。<br/><br/>' +
    b('3. 做一件有掌控感的事。') + '<br/>' +
    '哪怕只是整理一个抽屉。完成一件事带来的掌控感，比刷10条短视频有效得多。'
)
parts.append(box2)
parts.append(dot)

parts.append(h2('03 走出"等待模式"的三个实操步骤'))
parts.append(pp(b('第一步：识别你在等什么')))
parts.append(pp('拿出一张纸，写下你正在等待的那些条件——'))

box3 = bx(
    '"等我不忙了，我就开始锻炼"' + '<br/>' +
    '"等我准备好了，我就开始做自媒体"' + '<br/>' +
    '"等孩子大一点，我就有自己的时间了"' + '<br/>' +
    '"等我心情好了，我就开始认真生活"'
)
parts.append(box3)
parts.append(pp(b('现在，在每个"等"字后面加一句话：')))
parts.append(jq('"如果永远等不到那一天，我现在能做的最小的一件事是什么？"'))

parts.append(pp(
    '比如：' + b('"等我不忙了"') + '  → ' + b('"我今天能不能先做5个俯卧撑？"') + '<br/>'
    + b('"等我准备好了"') + '  → ' + b('"我今天能不能先写100个字？"') + '<br/>'
    + b('"等心情好了"') + '  → ' + b('"我今天能不能先做一件让我心情好一点的事？"')
))

parts.append(pp(b('第二步：建立"最小行动"习惯')))
parts.append(pp('把你想做的事，缩小到不可能失败的程度：'))

box4 = bx(
    '想锻炼 → 每天只做1个俯卧撑<br/>' +
    '想写作 → 每天只写50个字<br/>' +
    '想读书 → 每天只读1页<br/>' +
    '想学英语 → 每天只背1个单词'
)
parts.append(box4)
parts.append(pp(b('这不是开玩笑。') + '这个方法叫"微习惯"。关键是：当你只要求自己做1个俯卧撑时，你通常会做10个。因为最难的是"开始"这两个字。'))

parts.append(pp(b('第三步：给自己建一个"完成清单"')))
parts.append(pp('大部分人每天列的待办清单，有8条，能完成2条就不错了。剩下的6条会变成你的心理负担。'))
parts.append(pp(b('换一种方式：睡前写"已完成清单"。')))
parts.append(pp('今天做完了什么？哪怕再小的事，写下来。完成感是正反馈的燃料。'))
parts.append(pp('当你连续7天看到自己"每天都有完成的事"，你的大脑会慢慢相信：' + b('"我是有能力掌控生活的。"')))
parts.append(dot)

parts.append(h2('04 你不需要等到"准备好了"才开始'))
parts.append(pp(b('你永远不可能准备好。')))
parts.append(pp('因为"准备好了"是一个伪概念。等你准备好的时候，条件又变了。你又要重新准备。'))
parts.append(pp('那些过得越来越好的人，不是因为他们准备好了。' + b('是因为他们先开始做了，然后边做边调整。')))
parts.append(pp('我以前总觉得，要把所有事情都想清楚了才能行动。后来我发现——想清楚是行动的结果，不是行动的前提。'))
parts.append(pp('就像学游泳，你不可能在岸上学会了再下水。你得先下水，呛几口水，才能真的学会。'))

parts.append(jq('不要把"等"当作准备。不要把"想"当作行动。不要把"收藏"当作学会。'))
parts.append(pp(b('从今天开始，做一件最小的、你一直等但没做的事。')))
parts.append(pp('不需要完美。不需要准备好。' + b('只需要开始。')))
parts.append('<p style="text-align:center;margin:40px 0 20px;color:#888888;font-size:14px;letter-spacing:2px;">共 勉</p>')
parts.append('<p style="text-align:center;color:#CCCCCC;font-size:12px;">- END -</p>')

HTML = '\n'.join(parts)
if cover_url:
    HTML = '<p style="text-align:center;"><img src="' + cover_url + '" style="max-width:100%;width:100%;border-radius:8px;display:block;margin:0 auto 20px;" /></p>\n' + HTML

print('2. Creating draft...')

# Try to upload thumb
thumb_id = '6ufEzSKl1hzaIE6NlkMAMX2pSNZL9F1477dZmZu2zKgkD5d0NJMCLdeGQfFPP4qj'
thumb_path = r'C:\Users\CCC\封面-等得到.png'
if os.path.exists(thumb_path):
    with open(thumb_path, 'rb') as f:
        resp = requests.post(
            'https://api.weixin.qq.com/cgi-bin/material/add_material?access_token=' + token + '&type=thumb',
            files={'media': ('thumb.png', f, 'image/png')}
        )
        r2 = resp.json()
        if 'media_id' in r2:
            thumb_id = r2['media_id']
            print('  Thumb updated')

body = {'articles': [{'title': TITLE, 'content': HTML, 'thumb_media_id': thumb_id}]}
body_str = json.dumps(body, ensure_ascii=False)
resp = requests.post(
    'https://api.weixin.qq.com/cgi-bin/draft/add?access_token=' + token,
    data=body_str.encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}
)
result = resp.json()

if 'media_id' in result:
    print('  \n' + '=' * 50)
    print('  [OK] 草稿创建成功！')
    print('  Media ID:', result['media_id'])
    print('  Go: https://mp.weixin.qq.com')
    print('=' * 50)
else:
    print('  FAIL:', json.dumps(result, ensure_ascii=False))
