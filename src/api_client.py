"""
API Client Module

This module provides a simple API client for fetching data from remote servers.
注意：此模块存在错误处理方式不一致的问题，需要重构。
"""

import requests
import json


def fetch_user_data(user_id):
    """
    Fetch user data from the API.
    
    问题：使用 print 输出错误，返回 None 表示失败
    """
    if not user_id:
        print("Error: user_id is required")
        return None
    
    url = f"https://api.example.com/users/{user_id}"
    
    try:
        print(f"Fetching data from {url}")
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            print("Successfully fetched user data")
            return response.json()
        else:
            print(f"Error: API returned status {response.status_code}")
            return None
    except requests.RequestException as e:
        print(f"Error: Request failed - {e}")
        return None


def parse_api_response(response_text):
    """
    Parse JSON response from API.
    
    问题：混合使用异常和返回值表示错误
    """
    if not response_text:
        print("Warning: Empty response text")
        return {}
    
    try:
        data = json.loads(response_text)
        print("Successfully parsed JSON response")
        return data
    except json.JSONDecodeError as e:
        print(f"Error: Failed to parse JSON - {e}")
        raise ValueError(f"Invalid JSON: {e}")


def validate_api_key(api_key):
    """
    Validate the API key format.
    
    问题：使用 print 输出错误，返回 False 表示失败
    """
    if not api_key:
        print("Error: API key is missing")
        return False
    
    if len(api_key) < 10:
        print("Error: API key is too short")
        return False
    
    print("API key validation passed")
    return True


def post_data(endpoint, payload, api_key):
    """
    Post data to the API endpoint.
    
    问题：错误处理不一致，有些地方抛出异常，有些地方返回 None
    """
    if not validate_api_key(api_key):
        print("Error: Invalid API key, cannot post data")
        return None
    
    if not endpoint:
        raise ValueError("Endpoint cannot be empty")
    
    if not payload:
        print("Warning: Empty payload")
        payload = {}
    
    url = f"https://api.example.com{endpoint}"
    
    try:
        print(f"Posting data to {url}")
        headers = {"Authorization": f"Bearer {api_key}"}
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        
        if response.status_code == 201:
            print("Data posted successfully")
            return response.json()
        else:
            error_msg = f"Failed to post data: {response.status_code}"
            print(f"Error: {error_msg}")
            raise RuntimeError(error_msg)
    except requests.Timeout:
        print("Error: Request timed out")
        raise
    except requests.RequestException as e:
        print(f"Error: Request failed - {e}")
        return None


def handle_rate_limit(retry_after):
    """
    Handle API rate limiting.
    
    问题：应该使用日志记录而不是 print
    """
    if retry_after <= 0:
        print("Warning: Invalid retry_after value")
        retry_after = 60
    
    print(f"Rate limited. Waiting for {retry_after} seconds...")
    import time
    time.sleep(retry_after)
    print("Retrying request...")
