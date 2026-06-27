import argparse

from github_api import (
    create_repository,
    create_or_update_file,
    repository_exists
)


def create_project(project_name):

    description = "Repository created by Project Creator Agent"

    
    if repository_exists(project_name):

        print("Repository already exists!")

        return
    print(f"Creating repository '{project_name}'...")

    create_repository(
        project_name,
        description
    )

    print("Repository created successfully!")

    readme = f"""# {project_name}

This project was created automatically using the Project Creator Agent.
"""

    gitignore = """__pycache__/
*.pyc
.env
venv/
"""

    main_file = """print("Hello from Project Creator Agent!")"""

    create_or_update_file(
        project_name,
        "README.md",
        readme,
        "Add README"
    )

    create_or_update_file(
        project_name,
        ".gitignore",
        gitignore,
        "Add .gitignore"
    )

    create_or_update_file(
        project_name,
        "main.py",
        main_file,
        "Add starter file"
    )

    print("\nProject created successfully!")
    print("Repository :", project_name)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "project_name",
        help="Name of the repository to create"
    )

    args = parser.parse_args()

    create_project(args.project_name)