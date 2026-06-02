# Task Manager (CLI)

A small, dependency-free command-line task manager that stores tasks in a local `tasks.json` file. Written in Python for simple to-do tracking, listing, updating, marking, and deleting tasks.

## Features

- Add tasks with an auto-incrementing ID and timestamps
- Update task descriptions
- Delete tasks
- Mark tasks with status (e.g., `todo`, `in-progress`, `done`)
- List tasks and optionally filter by status

## Requirements

- Python 3.7+

No external packages required.

## Installation

Clone or download this repository. The project files are:

- `task_cli.py` — the CLI entrypoint
- `tasks.json` — local JSON storage for tasks (created automatically)

## Usage

Run commands from the repository directory. Examples below assume `python` is available on your PATH.

Basic command structure:

```
python task_cli.py [add|update|delete|mark|list] [options]
```

Commands:

- `add <description>` — Add a new task. Description should be a single argument (no automatic joining of multiple words).
- `update <id> <description>` — Update the description for the task with the given ID.
- `delete <id>` — Remove the task with the given ID.
- `mark <id> <status>` — Set the task `status` (for example `todo`, `in-progress`, `done`).
- `list [status]` — List all tasks; optionally provide a status to filter (e.g., `list done`).

### Examples

Add a task:

```
python task_cli.py add "Buy groceries"
```

Update a task description:

```
python task_cli.py update 1 "Buy groceries and milk"
```

Delete a task:

```
python task_cli.py delete 1
```

Mark a task complete:

```
python task_cli.py mark 2 done
```

List all tasks:

```
python task_cli.py list
```

List tasks filtered by status:

```
python task_cli.py list todo
```

## Data format (`tasks.json`)

Tasks are stored as a JSON object keyed by string IDs. Each task has the following structure:

```json
"1": {
	"id": 1,
	"description": "Example task",
	"status": "todo",
	"created_at": "2026-06-02T12:34:56",
	"updated_at": "2026-06-02T12:34:56"
}
```

The file is created automatically when a task is added.

## Notes & Limitations

- `add` expects the description as a single argument. If you need multi-word descriptions with the current script, wrap them in quotes.
- IDs are generated as incrementing integers stored as strings in the JSON keys.
- No concurrency control — avoid editing `tasks.json` from multiple processes simultaneously.

## Contributing

Contributions are welcome. Suggested small improvements:

- Support multi-word descriptions without requiring quotes.
- Add richer CLI parsing (argparse or click) for improved UX.
- Add unit tests and validation for `tasks.json` contents.

To contribute, fork the repo, make changes, and open a PR describing your changes.

## License

This project is provided under the MIT License. See the `LICENSE` file (if present) or add one to apply.

## Contact

If you have questions or want help extending this tool, open an issue or contact the repository owner.

## Resources

- Project roadmap / related reference: https://roadmap.sh/projects/task-tracker
