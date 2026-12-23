# -*- coding: utf-8 -*-
"""内容与配色单一数据源。

所有出现在 SVG 里的文字都必须定义在这里（或由 ASCII 动态拼出），
subset_font.py 据此收集字符集做字体子集化。
"""

# ---------------------------------------------------------------- palette --
PALETTE = {
    "ink":        "#4a4033",   # 褐墨线条
    "ink_soft":   "#7a6c58",
    "paper":      "#f9f3e6",   # 水彩纸底
    "paper_deep": "#efe4cc",
    "grass":      "#8cba72",
    "grass_deep": "#679458",
    "roxy":       "#4f79b3",   # 主题蓝
    "roxy_deep":  "#2f4f7d",
    "glow":       "#7fd6e8",   # 魔法青
    "gold":       "#e0b263",
    "red":        "#d1786c",
    "lavender":   "#a99bc9",
    "white":      "#fdfbf5",
}

# 透明底资产（章节标题 / 标签条）在浅色与深色主题下的墨色
THEME_INK = {
    "light": {"ink": PALETTE["ink"], "soft": PALETTE["ink_soft"],
              "line": "#a9997f", "chip": "#ffffff"},
    "dark":  {"ink": "#ebe3d2", "soft": "#b3a892",
              "line": "#6d6552", "chip": "#1b2230"},
}

SKY = {
    "dawn":  ("#b4c4df", "#f0dcc8", "#f8e8d2"),
    "day":   ("#86c2e5", "#cbe5f3", "#eef7f1"),
    "dusk":  ("#a591b5", "#e8b898", "#f5dab2"),
    "night": ("#121a33", "#26375c", "#465c86"),
}

# GitHub linguist 近似色，stats 卡语言条用
LANG_COLORS = {
    "Python": "#3572A5", "C": "#8a8a8a", "C++": "#f34b7d",
    "Shell": "#89e051", "Lua": "#000080", "HTML": "#e34c26",
    "CSS": "#663399", "CMake": "#DA3434", "JavaScript": "#f1e05a",
    "Makefile": "#427819", "Dockerfile": "#384d54", "TypeScript": "#3178c6",
    "Assembly": "#6E4C13", "Vim Script": "#199f4b", "Rust": "#dea584",
}
LANG_FALLBACK_COLOR = "#9a8f7d"

# ------------------------------------------------------------------- hero --
HERO_TITLE = "Huanfly"
HERO_MOTTO = "今天也要拿出真本事~"
HERO_SUB = "Embedded · Depth Vision · Edge AI"

# --------------------------------------------------------------- 章节标题 --
# (slug, 中文标题, 英文小字, 图标)
SECTIONS = [
    ("about", "关于我", "About", "quill"),
    ("works", "精选造物", "Selected Works", "chest"),
    ("notes", "技术探索", "Field Notes", "compass"),
    ("stack", "能力图谱", "Engineering Map", "grimoire"),
    ("stats", "冒险档案", "Adventure Profile", "orb"),
]

# --------------------------------------------------------- 关于我 · 标签条 --
FOCUS_TAGS = ["智能硬件", "实时系统", "深度视觉", "端侧 AI"]

# ------------------------------------------------------------ stack panel --
STACK_GROUPS = [
    ("硬件与实时系统", "roxy", ["C/C++", "MCU + SoC", "RTOS", "USB", "KiCad"]),
    ("系统与视觉感知", "grass_deep", ["Embedded Linux", "iToF / RGB-D", "ROS 2", "异构计算"]),
    ("端侧智能", "gold", ["llama.cpp", "ONNX Runtime", "离线语音", "回归评测"]),
    ("工程与工具", "lavender", ["Rust", "Python", "AI Agent", "HIL 验证", "Docker"]),
]

# ---------------------------------------------------------------- 项目卡片 --
PROJECT_CARDS = [
    {
        "slug": "ailink",
        "name": "ailink",
        "desc": "实现 AI 自动化开发全闭环",
        "lang": "C",
        "doodle": "usb_debugger",
        "accent": "grass_deep",
    },
    {
        "slug": "aime",
        "name": "Aime",
        "desc": "离线输入，打字不等模型",
        "lang": "C++",
        "doodle": "keyboard",
        "accent": "gold",
    },
    {
        "slug": "ai-usage",
        "name": "ai-usage",
        "desc": "多机 AI 用量与费用看板",
        "lang": "Rust",
        "doodle": "dashboard",
        "accent": "roxy",
    },
]

# ---------------------------------------------------------------- 技术探索 --
NOTE_CARDS = [
    {
        "slug": "itof",
        "tag": "深度视觉",
        "title": "iToF 测距：从相位差到深度图",
        "kind": "交互图解",
        "accent": "grass_deep",
    },
    {
        "slug": "cluster",
        "tag": "视觉算法",
        "title": "深度图小簇去除：膨胀分组与像素计数",
        "kind": "交互图解",
        "accent": "roxy",
    },
    {
        "slug": "x509",
        "tag": "工程决策",
        "title": "X.509 证书重名，为什么不改固件？",
        "kind": "架构取舍",
        "accent": "gold",
    },
]

# ------------------------------------------------------------------ 页脚 --
FOOTER_QUOTE = "把手上的事做好，把本事留在作品里。"
FOOTER_SIGN = "— Huanfly"

# -------------------------------------------------------------- stats 卡 --
STATS_LABELS = {
    "repos": "公开仓库",
    "stars": "获星",
    "followers": "关注者",
    "years": "冒险年数",
    "updated": "档案更新于",
}

# --------------------------------------------------------------- charset --
def charset():
    """收集所有 SVG 文字用到的字符 + 全量可打印 ASCII（动态数字/语言名）。"""
    chars = set(chr(c) for c in range(0x20, 0x7F))
    texts = [HERO_TITLE, HERO_MOTTO, HERO_SUB, FOOTER_QUOTE, FOOTER_SIGN]
    texts += FOCUS_TAGS
    texts += list(STATS_LABELS.values())
    for _slug, zh, en, _icon in SECTIONS:
        texts += [zh, en]
    for name, _c, items in STACK_GROUPS:
        texts.append(name)
        texts += items
    for p in PROJECT_CARDS:
        texts += [p["name"], p["desc"], p["lang"]]
    for n in NOTE_CARDS:
        texts += [n["tag"], n["title"], n["kind"]]
    texts.append("「」·—。，、：；！？（）年月日时·Lv巡礼中")
    for t in texts:
        chars.update(t)
    chars.discard("\n")
    return "".join(sorted(chars))


if __name__ == "__main__":
    cs = charset()
    print(f"{len(cs)} chars")
    print(cs)
