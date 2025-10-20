import requests
import logging

def get_github_user(username):
    try:

        response = requests.get(f'https://api.github.com/users/{username}')# This method uses the extracted user info method to extract the info that we need from the GitHub API response
        if response.status_code == 404: #if not found
            return None, f"Username: {username} not found"
        response.raise_for_status()
        response_json = response.json()
        user_info = extract_user_info(response_json)
        return user_info, None 
    except Exception as e:
        logging(e)
        return None, "Error fetching GibHub user data"

def extract_user_info(json_response):
    return {
        'login': json_response.get('login'),
        'name': json_response.get('name'),
        'avatar_url': json_response.get('avatar_url'),
        'home_page': json_response.get('html_url'),
        'public_repos': json_response.get('public_repos'),
    }
# This method extracts specific user information from the GitHub API. Can add or remove fields for whatever info is needed.