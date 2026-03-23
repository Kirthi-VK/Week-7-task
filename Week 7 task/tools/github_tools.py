import requests

def get_repo_info(repo):

    url = f"https://api.github.com/repos/{repo}"

    response = requests.get(url)

    if response.status_code != 200:
        return {"error": "Repo not found"}

    data = response.json()

    return {
        "name": data["name"],
        "stars": data["stargazers_count"],
        "language": data["language"],
        "url": data["html_url"]
    }