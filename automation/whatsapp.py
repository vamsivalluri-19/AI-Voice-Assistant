import os
import time
import subprocess

import pywhatkit
import pyautogui

from datetime import datetime


class WhatsAppService:

    def __init__(self):

        self.desktop_delay = 5

    # ==================================
    # WhatsApp Web (pywhatkit)
    # ==================================

    def send_message(
        self,
        phone_number,
        message,
        wait_time=15
    ):

        try:

            now = datetime.now()

            hour = now.hour
            minute = now.minute + 1

            if minute >= 60:

                hour += 1
                minute = minute % 60

            pywhatkit.sendwhatmsg(
                phone_no=phone_number,
                message=message,
                time_hour=hour,
                time_min=minute,
                wait_time=wait_time,
                tab_close=True,
                close_time=3
            )

            return {
                "success": True,
                "message": "WhatsApp Web message scheduled"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    # ==================================
    # Instant Web Message
    # ==================================

    def send_instant_message(
        self,
        phone_number,
        message,
        wait_time=10
    ):

        try:

            pywhatkit.sendwhatmsg_instantly(
                phone_no=phone_number,
                message=message,
                wait_time=wait_time,
                tab_close=True,
                close_time=3
            )

            return {
                "success": True,
                "message": "Instant message sent"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    # ==================================
    # Send Image
    # ==================================

    def send_image(
        self,
        phone_number,
        image_path,
        caption=""
    ):

        try:

            pywhatkit.sendwhats_image(
                receiver=phone_number,
                img_path=image_path,
                caption=caption,
                wait_time=15,
                tab_close=True,
                close_time=3
            )

            return {
                "success": True,
                "message": "Image sent successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    # ==================================
    # WhatsApp Desktop App
    # ==================================

    def open_desktop_app(self):

        try:

            possible_paths = [

                os.path.expandvars(
                    r"%LOCALAPPDATA%\WhatsApp\WhatsApp.exe"
                ),

                r"C:\Program Files\WindowsApps"
            ]

            for path in possible_paths:

                if os.path.exists(path):

                    subprocess.Popen(path)

                    return True

            os.system("start whatsapp:")

            return True

        except Exception:

            return False

    # ==================================
    # Send Through Desktop App
    # ==================================

    def send_desktop_message(
        self,
        contact_name,
        message
    ):

        try:

            self.open_desktop_app()

            time.sleep(
                self.desktop_delay
            )

            # Search Contact

            pyautogui.hotkey(
                "ctrl",
                "f"
            )

            time.sleep(1)

            pyautogui.write(
                contact_name,
                interval=0.05
            )

            time.sleep(2)

            pyautogui.press(
                "enter"
            )

            time.sleep(1)

            # Type Message

            pyautogui.write(
                message,
                interval=0.03
            )

            pyautogui.press(
                "enter"
            )

            return {

                "success": True,

                "message":
                f"Message sent to {contact_name}"

            }

        except Exception as e:

            return {

                "success": False,

                "error": str(e)

            }

    # ==================================
    # Open Chat By Phone
    # ==================================

    def open_chat(
        self,
        phone_number
    ):

        try:

            import webbrowser

            webbrowser.open(

                f"https://wa.me/{phone_number}"

            )

            return {

                "success": True

            }

        except Exception as e:

            return {

                "success": False,

                "error": str(e)

            }