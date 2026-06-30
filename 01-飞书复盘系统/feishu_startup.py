"""
设置飞书复盘开机自启动
运行一次即可：
    python feishu_startup.py install   # 安装开机启动
    python feishu_startup.py remove    # 移除开机启动
    python feishu_startup.py run       # 手动运行一次测试
"""
import os
import sys
import subprocess


TASK_NAME = 'FeishuDailyReview'
SCRIPT_PATH = r'C:\Users\CCC\ClaudeCode\01-飞书复盘系统\feishu_review.py'
PYTHON_PATH = r'C:\Users\CCC\AppData\Local\Programs\Python\Python312\python.exe'


def install():
    """安装 Windows 计划任务：每天登录时运行"""
    # 找到 python 路径
    python = PYTHON_PATH
    if not os.path.exists(python):
        python = 'python'  # fallback to PATH

    cmd = (
        f'Unregister-ScheduledTask -TaskName "{TASK_NAME}" -Confirm:$false -ErrorAction SilentlyContinue; '
        f'$action = New-ScheduledTaskAction -Execute "{python}" -Argument \'"{SCRIPT_PATH}"\'; '
        f'$trigger = New-ScheduledTaskTrigger -AtLogOn; '
        f'$principal = New-ScheduledTaskPrincipal -UserId "$env:USERNAME" -LogonType Interactive -RunLevel Limited; '
        f'$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -MultipleInstances IgnoreNew; '
        f'Register-ScheduledTask -TaskName "{TASK_NAME}" -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Description "开机自动拉取飞书数据并生成每日复盘"; '
        f'Write-Host "开机自启动已设置: {TASK_NAME}"'
    )

    subprocess.run(['powershell', '-Command', cmd], shell=True)
    print(f'已安装开机自启动任务: {TASK_NAME}')
    print(f'每次开机登录后会自动运行: {SCRIPT_PATH}')
    print(f'复盘报告保存位置: C:\\Users\\CCC\\每日复盘.md')


def remove():
    subprocess.run(
        ['powershell', '-Command',
         f'Unregister-ScheduledTask -TaskName "{TASK_NAME}" -Confirm:$false -ErrorAction SilentlyContinue'],
        shell=True
    )
    print(f'已移除开机自启动任务: {TASK_NAME}')


def run_now():
    """手动运行一次"""
    print('手动运行飞书复盘...')
    subprocess.run([PYTHON_PATH, SCRIPT_PATH], cwd=r'C:\Users\CCC\ClaudeCode\01-飞书复盘系统')


if __name__ == '__main__':
    action = sys.argv[1] if len(sys.argv) > 1 else 'install'
    if action == 'install':
        install()
    elif action == 'remove':
        remove()
    elif action == 'run':
        run_now()
    else:
        print(f'用法: python feishu_startup.py [install|remove|run]')
