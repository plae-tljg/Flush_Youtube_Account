"""
视频播放器：处理搜索和播放视频的逻辑
"""

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config import (
    YOUTUBE_URL, VIDEOS_PER_CATEGORY, VIDEO_WATCH_TIME,
    DELAY_BETWEEN_VIDEOS
)


class VideoPlayer:
    """处理视频搜索和播放"""
    
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
    
    def search_video(self, keyword):
        """搜索视频"""
        try:
            print(f"正在搜索: {keyword}")
            
            # 导航到YouTube主页
            self.driver.get(YOUTUBE_URL)
            time.sleep(2)
            
            # 找到搜索框
            search_box = self.wait.until(
                EC.presence_of_element_located((By.NAME, "search_query"))
            )
            
            # 清空搜索框并输入关键词
            search_box.clear()
            search_box.send_keys(keyword)
            time.sleep(1)
            search_box.send_keys(Keys.RETURN)
            
            # 等待搜索结果加载
            time.sleep(3)
            
            print(f"搜索完成: {keyword}")
            return True
            
        except (TimeoutException, NoSuchElementException) as e:
            print(f"搜索失败 {keyword}: {e}")
            return False
    
    def get_video_links(self, max_videos=VIDEOS_PER_CATEGORY):
        """从搜索结果中获取视频链接"""
        video_links = []
        
        try:
            # 等待搜索结果加载
            time.sleep(3)
            
            # 查找视频链接（YouTube的搜索结果链接选择器）
            # 注意：YouTube的结构可能会变化，这里使用常见的选择器
            video_elements = self.driver.find_elements(
                By.CSS_SELECTOR, 
                "a#video-title-link, a.yt-simple-endpoint.style-scope.ytd-video-renderer"
            )
            
            for element in video_elements[:max_videos]:
                try:
                    href = element.get_attribute("href")
                    if href and "/watch" in href:
                        video_links.append(href)
                except (AttributeError, ValueError):
                    continue
            
            # 如果上面没找到，尝试另一种选择器
            if not video_links:
                video_elements = self.driver.find_elements(
                    By.CSS_SELECTOR,
                    "a[href*='/watch']"
                )
                for element in video_elements[:max_videos]:
                    try:
                        href = element.get_attribute("href")
                        if href and href not in video_links:
                            video_links.append(href)
                    except (AttributeError, ValueError):
                        continue
            
            print(f"找到 {len(video_links)} 个视频链接")
            return video_links[:max_videos]
            
        except (TimeoutException, NoSuchElementException) as e:
            print(f"获取视频链接时出错: {e}")
            return []
    
    def play_video(self, video_url):
        """播放视频"""
        try:
            print(f"正在播放视频: {video_url}")
            self.driver.get(video_url)
            time.sleep(3)
            
            # 等待视频加载
            try:
                # 尝试点击播放按钮（如果存在）
                play_button = self.wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.ytp-play-button"))
                )
                play_button.click()
            except TimeoutException:
                # 视频可能已经自动播放
                pass
            
            # 等待视频播放指定时长
            print(f"观看视频 {VIDEO_WATCH_TIME} 秒...")
            time.sleep(VIDEO_WATCH_TIME)
            
            # 可以添加一些交互行为，比如向下滚动看评论（模拟真实用户行为）
            try:
                self.driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight / 3);")
                time.sleep(2)
            except (TimeoutException, NoSuchElementException):
                pass
            
            print(f"视频播放完成: {video_url}")
            return True
            
        except (TimeoutException, NoSuchElementException) as e:
            print(f"播放视频失败 {video_url}: {e}")
            return False
    
    def watch_category_videos(self, keywords, category_name):
        """观看某个类别的视频"""
        print(f"\n{'='*60}")
        print(f"开始处理类别: {category_name}")
        print(f"{'='*60}\n")
        
        videos_watched = 0
        
        for keyword in keywords:
            if videos_watched >= VIDEOS_PER_CATEGORY:
                break
            
            # 搜索视频
            if not self.search_video(keyword):
                continue
            
            # 获取视频链接
            video_links = self.get_video_links(VIDEOS_PER_CATEGORY - videos_watched)
            
            if not video_links:
                print(f"未找到视频，尝试下一个关键词")
                continue
            
            # 播放视频
            for video_url in video_links:
                if videos_watched >= VIDEOS_PER_CATEGORY:
                    break
                
                if self.play_video(video_url):
                    videos_watched += 1
                    print(f"已观看 {videos_watched}/{VIDEOS_PER_CATEGORY} 个视频\n")
                
                # 视频之间的延迟
                if videos_watched < VIDEOS_PER_CATEGORY:
                    time.sleep(DELAY_BETWEEN_VIDEOS)
        
        print(f"类别 {category_name} 处理完成，共观看 {videos_watched} 个视频")
        print()
        return videos_watched

