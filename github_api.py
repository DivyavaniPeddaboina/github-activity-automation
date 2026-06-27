from dotenv import load_dotenv
import os
import requests
import base64

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

if not GITHUB_TOKEN:
    raise Exception("GitHub Token not found in .env file")

BASE_URL = "https://api.github.com"


# -----------------------------
# Authentication Headers
# -----------------------------
def get_headers():
    return {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json"
    }


# -----------------------------
# Get Username
# -----------------------------
def get_authenticated_user():

    url = f"{BASE_URL}/user"

    response = requests.get(
        url,
        headers=get_headers()
    )

    if response.status_code != 200:
        raise Exception("Unable to fetch authenticated user")

    return response.json()["login"]


# -----------------------------
# Get Valid Repositories
# -----------------------------
def get_valid_repositories():

    url = f"{BASE_URL}/user/repos"

    response = requests.get(
        url,
        headers=get_headers()
    )

    if response.status_code != 200:
        raise Exception("Unable to fetch repositories")

    repositories = response.json()

    valid_repositories = []

    for repo in repositories:

        if repo["fork"]:
            continue

        if repo["archived"]:
            continue
        if repo["owner"]["login"] == get_authenticated_user():
            valid_repositories.append(repo)

    return valid_repositories
# -----------------------------
# Encode File
# -----------------------------
def encode_content(content):

    return base64.b64encode(
        content.encode("utf-8")
    ).decode("utf-8")


# -----------------------------
# Decode File
# -----------------------------
def decode_content(encoded_content):

    return base64.b64decode(
        encoded_content
    ).decode("utf-8")


# -----------------------------
# Read File From Repository
# -----------------------------
def get_file_contents(repository_name, file_name):

    username = get_authenticated_user()

    url = (
        f"{BASE_URL}/repos/"
        f"{username}/"
        f"{repository_name}/contents/{file_name}"
    )

    response = requests.get(
        url,
        headers=get_headers()
    )

    if response.status_code == 404:
        return None

    if response.status_code != 200:
        raise Exception(
            f"GitHub Error : {response.status_code}"
        )

    return response.json()
# -----------------------------
# Create or Update File
# -----------------------------
def create_or_update_file(repository_name,
                          file_name,
                          content,
                          commit_message):

    username = get_authenticated_user()

    url = (
        f"{BASE_URL}/repos/"
        f"{username}/"
        f"{repository_name}/contents/{file_name}"
    )

    existing_file = get_file_contents(
        repository_name,
        file_name
    )

    data = {
        "message": commit_message,
        "content": encode_content(content)
    }

    if existing_file:
        data["sha"] = existing_file["sha"]
    

    response = requests.put(
        url,
        headers=get_headers(),
        json=data
    )

    if response.status_code not in [200, 201]:
        raise Exception(
            f"GitHub Error : {response.status_code}\n{response.text}"
        )

    return response.json()
# -----------------------------
# Create Repository
# -----------------------------
def create_repository(
        repository_name,
        description):

    url = f"{BASE_URL}/user/repos"

    data = {
        "name": repository_name,
        "description": description,
        "private": False
    }

    response = requests.post(
        url,
        headers=get_headers(),
        json=data
    )

    if response.status_code != 201:
        raise Exception(
            f"Unable to create repository\n"
            f"{response.text}"
        )

    return response.json()
def repository_exists(repository_name):

    repositories = get_valid_repositories()

    for repo in repositories:

        if repo["name"].lower() == repository_name.lower():
            return True

    return False