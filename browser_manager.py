"""
浏览器管理器：处理浏览器初始化、登录等操作
"""

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from config import (
    BROWSER_TYPE, HEADLESS, YOUTUBE_URL, WAIT_TIMEOUT, IMPLICIT_WAIT
)


class BrowserManager:
    """管理浏览器实例和基本操作"""
    
    def __init__(self):
        self.driver = None
        self.wait = None
    
    def initialize_browser(self):
        """初始化浏览器"""
        if BROWSER_TYPE.lower() == "chrome":
            chrome_options = Options()
            
            if HEADLESS:
                chrome_options.add_argument("--headless")
            
            # 浏览器选项优化
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--window-size=1920,1080")
            
            # 使用webdriver-manager自动管理chromedriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # 隐藏webdriver特征
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
        else:
            raise ValueError(f"不支持的浏览器类型: {BROWSER_TYPE}")
        
        self.driver.implicitly_wait(IMPLICIT_WAIT)
        self.wait = WebDriverWait(self.driver, WAIT_TIMEOUT)
        print(f"浏览器初始化成功: {BROWSER_TYPE}")
    
    def login_required(self):
        """检查是否需要登录"""
        try:
            self.driver.get(YOUTUBE_URL)
            time.sleep(3)
            
            # 检查是否有登录按钮或者已登录状态
            try:
                # 尝试找到登录相关的元素
                self.wait.until(
                    EC.presence_of_element_located((By.XPATH, "//a[contains(@href, 'accounts.google.com')]"))
                )
                print("检测到需要登录")
                return True
            except TimeoutException:
                # 检查是否有用户头像（表示已登录）
                try:
                    self.driver.find_element(By.ID, "avatar-btn")
                    print("检测到已登录状态")
                    return False
                except NoSuchElementException:
                    print("登录状态不明确，建议手动登录")
                    return True
        except (TimeoutException, NoSuchElementException) as e:
            print(f"检查登录状态时出错: {e}")
            return True
    
    def wait_for_login(self):
        """等待用户手动登录"""
        print("\n" + "="*50)
        print("请在浏览器中手动登录您的YouTube账号")
        print("登录完成后，请在控制台输入 'y' 并按回车继续")
        print("="*50 + "\n")
        
        while True:
            user_input = input("已登录完成？(y/n): ").strip().lower()
            if user_input == 'y':
                # 验证是否真的登录了
                try:
                    self.driver.get(YOUTUBE_URL)
                    time.sleep(3)
                    self.driver.find_element(By.ID, "avatar-btn")
                    print("登录验证成功！")
                    return True
                except NoSuchElementException:
                    print("未检测到登录状态，请确认已登录")
                    continue
            else:
                print("请完成登录后输入 'y'")
    
    def close(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()
            print("浏览器已关闭")

