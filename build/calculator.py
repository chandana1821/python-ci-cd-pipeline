import requests


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def get_api_status():
    try:
        response = requests.get("https://api.github.com", timeout=5)
        return response.status_code
    except requests.RequestException:
        return 500


# Main execution block
if __name__ == "__main__":
    print("Addition:", add(5, 3))
    print("Subtraction:", subtract(5, 3))
    print("GitHub API Status Code:", get_api_status())
