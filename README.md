# GitHub Activity Automation System

## Project Overview

GitHub Activity Automation System is a Python-based automation project that interacts with the GitHub REST API to automate repository activities.

The project consists of two automation agents:

- Daily Commit Agent
- Project Creator Agent

The system securely authenticates using a GitHub Personal Access Token stored in a `.env` file and persists state between executions using JSON files.

---

# Features

## Daily Commit Agent

- Authenticates using GitHub REST API
- Fetches all repositories owned by the authenticated user
- Ignores forked repositories
- Ignores archived repositories
- Randomly selects one repository
- Avoids selecting yesterday's repository whenever possible
- Creates or updates an `activity.log` file
- Makes a random number (1–3) of commits
- Stores execution state
- Supports a `--force` flag for testing

---

## Project Creator Agent

- Creates a new public GitHub repository
- Automatically adds:
  - README.md
  - .gitignore
  - main.py starter file
- Prevents duplicate repository creation

---

# Technologies Used

- Python 3.10+
- GitHub REST API v3
- Requests
- python-dotenv
- JSON

---

# Project Structure

```
github-activity-automation/
│
├── .env
├── .gitignore
├── config.json
├── daily_commit.py
├── github_api.py
├── logger.py
├── project_creator.py
├── requirements.txt
├── state.json
├── utils.py
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd github-activity-automation
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Configuration

Create a `.env` file.

Example:

```env
GITHUB_TOKEN=your_personal_access_token
```

The token should have permission to:

- Repository access
- Contents Read & Write

---

# Running the Daily Commit Agent

```bash
python daily_commit.py
```

Force execution

```bash
python daily_commit.py --force
```

---

# Running the Project Creator Agent

Example

```bash
python project_creator.py MyNewRepository
```

This automatically creates

- GitHub repository
- README.md
- .gitignore
- main.py

---

# Configuration File

The project uses `config.json` for configurable values such as:

- Tracking filename
- Minimum commits
- Maximum commits
- Commit messages

No source code changes are required to modify these values.

---

# State Management

The project stores execution information inside `state.json`.

It records:

- Last execution date
- Previously selected repository

This ensures the automation behaves correctly across multiple executions.

---

# Logging

Logging is implemented using Python's logging module.

Logs are written to:

```
automation.log
```

and are also displayed on the console.

---

# Troubleshooting

## GitHub Token not found

Verify that the `.env` file exists and contains:

```env
GITHUB_TOKEN=your_token
```

---

## Repository already exists

Choose another repository name or delete the existing repository.

---

## GitHub API Error

Verify:

- Internet connection
- GitHub token permissions
- Repository ownership

---

# Future Improvements

- Automatic scheduling using Task Scheduler or Cron
- Unit testing
- GitHub Actions integration
- Email notifications
- Support for multiple GitHub accounts

---

# Author

Divyavani Peddaboina

B.Tech Artificial Intelligence & Machine Learning