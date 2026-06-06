import os
import subprocess

class DesktopControl:

    def open_app(self, app_name):
        apps = {
            "notepad": "notepad",
            "calculator": "calc",
            "paint": "mspaint",
            "cmd": "cmd",
            "powershell": "powershell",
            "explorer": "explorer",
            "task_manager": "taskmgr",
            "vscode": "code"
        }
        
        cmd = apps.get(app_name.lower())
        if cmd:
            os.system(f"start {cmd}")
            return True
        else:
            try:
                os.system(f"start {app_name}")
                return True
            except:
                return False
                
    def system_command(self, cmd):
        if cmd == "shutdown":
            os.system("shutdown /s /t 1")
        elif cmd == "restart":
            os.system("shutdown /r /t 1")
        elif cmd == "lock":
            os.system("rundll32.exe user32.dll,LockWorkStation")
        elif cmd == "sleep":
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    def take_screenshot(self):
        import pyautogui
        from datetime import datetime
        filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        pyautogui.screenshot(filename)
        return filename