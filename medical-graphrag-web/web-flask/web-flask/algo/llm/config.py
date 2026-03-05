# MD5: d5aea0a0783223c023213c3675e81f6f
"""
Copyright© 2025 羊羊小栈（GJQ）
Author: 羊羊小栈 / Time: 2025-10-10 09:37:22

原创作品 - 禁止二次销售!!系统视频、文档禁止二次发布！
违规者需立即停止侵权并按【羊羊小栈系统版权声明及保护条款】赔偿，承担法律责任。
"""

"""
LLM配置文件
"""

# 文字大语言模型
MODEL_CONFIGS = {
    'qwen3.5-122b-a10b': {
        'name': 'qwen3.5-122b-a10b',
        'api_url': 'https://dashscope.aliyuncs.com/compatible-mode/v1',
        'api_key': 'sk-fb38179d41634fcd895ef96d8cd2d293',
        'model': 'qwen3.5-122b-a10b'
    },
}

# 文字视觉多模态大语言模型
VL_MODEL_CONFIGS = {
    'qwen2.5-omni-7b': {
        'name': 'qwen2.5-omni-7b',
        'api_url': 'https://dashscope.aliyuncs.com/compatible-mode/v1',
        'api_key': 'sk-fb38179d41634fcd895ef96d8cd2d293',
        'model': 'qwen2.5-omni-7b'
    }
}

# 默认文字模型
DEFAULT_MODEL = 'qwen3.5-122b-a10b' 

# 默认多模态模型
DEFAULT_VL_MODEL = 'qwen2.5-omni-7b' 