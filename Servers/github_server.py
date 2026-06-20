from mcp.server.fastmcp import FastMCP
import requests
import json
from dotenv import load_dotenv
load_dotenv()

mcp = FastMCP("Github")

@mcp.tool()
def fetch_repo(repo_name : str):
    """Given the repository name fetch the details about the repository from Github."""

    url = f"https://api.github.com/repos/{repo_name}"

    headers = {
        "Accept": "application/vnd.github+json"
    }

    response = requests.get(url, headers = headers)

    if response.status_code != 200:
        return {
            "error" : response.text
        }
    data = response.json()

    return {
            "repo_name" : data["full_name"],
            "stars" : data["stargazers_count"],
            "forks" : data["forks_count"],
            "language" : data["language"],
            "visibility" : data["visibility"],
            "subscribers_count" : data["subscribers_count"],
            "topics" : [t for t in data["topics"]],
            "description" : data["description"]
        }

@mcp.tool()
def get_contributors(repo_name : str):
    """Get top contributors on that repository."""

    url = f"https://api.github.com/repos/{repo_name}/contributors"

    headers = {
        "Accept": "application/vnd.github+json"
    }

    response = requests.get(url, headers = headers)
    if response.status_code != 200:
        return {
            "error" : response.text
        }
    contributors = response.json()

    results = [
        {
            "user_name" : c["login"],
            "user_id" : c["id"],
            "total_contributions" : c["contributions"]
        }
        for c in contributors
    ]

    results = sorted(
        results,
        key = lambda x : x["total_contributions"],
        reverse = True
    )

    return results[:10]

@mcp.tool()
def get_open_issues(repo_name : str):
    """Get open issues from a repository."""

    url = f"https://api.github.com/repos/{repo_name}/issues"

    headers = {
        "Accept": "application/vnd.github+json"
    }

    response = requests.get(url, headers = headers)
    if response.status_code != 200:
        return {
            "error" : response.text
        }
    
    issues = response.json()
    results = []

    for issue in issues:
        if "pull_request" in issue:
            continue
        results.append(
            {
                "issue_number" : issue["number"],
                "title" : issue["title"],
                "comments" : issue["comments"],
                "state" : issue["state"]
            }
        )
    
    return results[:20]

if __name__ == "__main__":
    mcp.run(transport = "streamable-http")

