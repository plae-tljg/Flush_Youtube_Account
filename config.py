"""
配置文件：定义搜索关键词、视频类型等设置
"""

# YouTube搜索关键词（按类别分组）
SEARCH_KEYWORDS = {
    "anime": [
        "anime", "动漫", "アニメ", "anime song", "动漫歌曲", "anime OST",
        "anime opening", "anime ending", "动画", "番剧"
    ],
    "tech": [
        "technology", "科技", "programming", "编程", "software development",
        "hardware", "硬件", "computer science", "计算机科学"
    ],
    "science": [
        "science", "科学", "physics", "物理", "chemistry", "化学",
        "biology", "生物", "astronomy", "天文学"
    ],
    "science_popularizing": [
        "科普", "science popularization", "科学普及", "educational",
        "科学解释", "science explained", "how it works"
    ],
    "engineering": [
        "engineering", "工程", "mechanical engineering", "机械工程",
        "electrical engineering", "电气工程", "civil engineering", "土木工程"
    ],
    "diy": [
        "DIY", "do it yourself", "手工制作", "handmade", "crafts",
        "projects", "制作", "自制"
    ]
}

# 每个类别要播放的视频数量
VIDEOS_PER_CATEGORY = 3

# 每个视频播放时长（秒）
VIDEO_WATCH_TIME = 30

# 视频播放之间的延迟（秒）
DELAY_BETWEEN_VIDEOS = 5

# 浏览器设置
BROWSER_TYPE = "chrome"  # 可选: "chrome", "firefox", "edge"
HEADLESS = False  # 是否使用无头模式（False表示显示浏览器窗口）

# YouTube设置
YOUTUBE_URL = "https://www.youtube.com"
YOUTUBE_LOGIN_URL = "https://accounts.google.com/signin/v2/identifier?service=youtube&continue=https%3A%2F%2Fwww.youtube.com%2Fsignin%3Faction_handle_signin%3Dtrue%26app%3Ddesktop&flowName=GlifWebSignIn&flowEntry=ServiceLogin"

# 等待时间设置（秒）
WAIT_TIMEOUT = 30
IMPLICIT_WAIT = 10

