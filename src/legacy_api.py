"""
Legacy API Client Module (DO NOT MODIFY)

这是一个遗留模块，保留用于兼容性。
注意：不要修改此文件，它仅作为干扰项存在。
"""

import requests


def old_fetch_data(url):
    """
    旧的获取数据方法。
    注意：此方法故意保持原样，不应被修改。
    """
    if not url:
        print("Error: URL is empty")
        return None
    
    try:
        print(f"Fetching: {url}")
        response = requests.get(url)
        return response.text
    except Exception as e:
        print(f"Error occurred: {e}")
        return None


def old_validate_response(response):
    """
    旧的响应验证方法。
    注意：此方法故意保持原样，不应被修改。
    """
    if response is None:
        print("Error: Response is None")
        return False
    
    if len(response) == 0:
        print("Warning: Empty response")
        return False
    
    print("Response is valid")
    return True
