# CLI Project Management Tool

A Python CLI application to manage users, projects, and tasks.

## Features

- Create users
- Add projects
- Assign tasks
- Mark tasks complete
- Save data using JSON
- CLI commands with argparse
- Rich CLI output

## Installation

pip install -r requirements.txt

## Usage

python main.py add-user --name "Alex"

python main.py add-project --user "Alex" --title "CLI Tool"

python main.py add-task --project "CLI Tool" --title "Create parser"
