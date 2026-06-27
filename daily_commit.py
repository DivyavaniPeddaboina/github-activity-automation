import random
import json
from datetime import date
import argparse
from github_api import (
    get_valid_repositories,
    get_file_contents,
    create_or_update_file
)

from utils import load_state, save_state
def load_config():

    with open("config.json", "r") as file:
        return json.load(file)


def choose_repository():

    repositories = get_valid_repositories()

    state = load_state()

    today = str(date.today())

    if state["last_run_date"] == today:
        print("Already executed today.")
        return None

    previous_repo = state["last_repository"]

    available = [
        repo
        for repo in repositories
        if repo["name"] != previous_repo
    ]

    if len(available) == 0:
        available = repositories

    selected = random.choice(available)

    state["last_repository"] = selected["name"]
    state["last_run_date"] = today

    save_state(state)

    return selected

if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--force",
        action="store_true",
        help="Force execution even if already executed today."
    )

    args = parser.parse_args()

    if args.force:

        state = load_state()
        state["last_run_date"] = ""
        save_state(state)

    repository = choose_repository()

    if repository is None:
        exit()

    config = load_config()

    tracking_file = config["tracking_file"]

    existing_file = get_file_contents(
        repository["name"],
        tracking_file
    )

    if existing_file:

        import base64

        content = base64.b64decode(
            existing_file["content"]
        ).decode()

    else:

        content = ""

    commit_count = random.randint(
        config["min_commits"],
        config["max_commits"]
    )

    for i in range(commit_count):

        content += (
            f"{date.today()} - "
            f"Automated Commit {i+1}\n"
        )

        message = random.choice(
            config["commit_messages"]
        )

        create_or_update_file(
            repository["name"],
            tracking_file,
            content,
            message
        )

    print(f"\n{commit_count} Commit(s) Successful!")
    print("Repository :", repository["name"])