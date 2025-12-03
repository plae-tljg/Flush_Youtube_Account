"""
主程序：协调所有功能，执行YouTube算法训练
"""

import time
import random
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from browser_manager import BrowserManager
from video_player import VideoPlayer
from config import SEARCH_KEYWORDS


def main():
    """主函数"""
    browser_manager = BrowserManager()
    video_player = None
    
    try:
        # 初始化浏览器
        print("正在初始化浏览器...")
        browser_manager.initialize_browser()
        
        # 检查登录状态
        if browser_manager.login_required():
            browser_manager.wait_for_login()
        
        # 创建视频播放器
        video_player = VideoPlayer(browser_manager.driver, browser_manager.wait)
        
        # 统计信息
        total_videos = 0
        
        # 按类别处理视频
        categories = list(SEARCH_KEYWORDS.keys())
        
        # 随机打乱类别顺序（模拟真实用户行为）
        random.shuffle(categories)
        
        for category in categories:
            keywords = SEARCH_KEYWORDS[category]
            
            # 随机选择部分关键词
            selected_keywords = random.sample(
                keywords, 
                min(len(keywords), 3)
            )
            
            watched = video_player.watch_category_videos(
                selected_keywords, 
                category
            )
            total_videos += watched
            
            # 类别之间的延迟
            if category != categories[-1]:
                delay = random.randint(10, 20)
                print(f"等待 {delay} 秒后继续下一个类别...\n")
                time.sleep(delay)
        
        print("\n" + "="*60)
        print("所有视频处理完成！")
        print(f"总共观看了 {total_videos} 个视频")
        print("="*60)
        
        # 保持浏览器打开一段时间，让YouTube记录用户行为
        print("\n保持浏览器打开 30 秒以记录用户行为...")
        time.sleep(30)
        
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
    except (TimeoutException, NoSuchElementException) as e:
        print(f"\n程序执行出错: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # 关闭浏览器
        if browser_manager:
            browser_manager.close()


if __name__ == "__main__":
    main()

