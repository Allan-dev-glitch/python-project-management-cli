import argparse
from users import User
from storage import save_data
from rich import print




users = []


def add_user(name):
    user = User(name)
    users.append(user)
    print(f"[green]User {name} added[/green]")


def add_project(user_name, title):
    for user in users:
        if user.name == user_name:
            user.add_project(title)
            print(f"[blue]Project added[/blue]")
            return

    print("[red]User not found[/red]")


def add_task(project_title, task_title):
    for user in users:
        for project in user.projects:
            if project.title == project_title:
                project.add_task(task_title)
                print("[green]Task added[/green]")
                return


def list_projects(user_name):
    for user in users:
        if user.name == user_name:
            for p in user.projects:
                print(p)
            return


parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(dest="command")

add_user_cmd = subparsers.add_parser("add-user")
add_user_cmd.add_argument("--name")

add_project_cmd = subparsers.add_parser("add-project")
add_project_cmd.add_argument("--user")
add_project_cmd.add_argument("--title")

add_task_cmd = subparsers.add_parser("add-task")
add_task_cmd.add_argument("--project")
add_task_cmd.add_argument("--title")

list_cmd = subparsers.add_parser("list-projects")
list_cmd.add_argument("--user")

args = parser.parse_args()

if args.command == "add-user":
    add_user(args.name)

elif args.command == "add-project":
    add_project(args.user, args.title)

elif args.command == "add-task":
    add_task(args.project, args.title)

elif args.command == "list-projects":
    list_projects(args.user)

save_data(users)