# Study Planner

A small Django web app for tracking study tasks: add a task with a subject and
deadline, edit it, mark it complete, or delete it. Pending tasks are listed
first, ordered by deadline, and overdue tasks are highlighted.

Built as a hands-on Django CRUD project (models, forms, views, templates,
migrations, admin, and tests).

## Screenshots

Seeded demo data (generic subjects, created with `python manage.py seed_demo`)
— not real personal data.

![Study Planner task list with seeded demo tasks](docs/screenshots/study-planner-home.svg)

![Add Task form](docs/screenshots/study-planner-add-task.svg)

## Features

- **Create / edit / complete / delete** study tasks (title, subject, deadline)
- **Smart ordering** — pending tasks first, earliest deadline first
- **Overdue highlighting** — pending tasks past their deadline get a red
  "Overdue" badge; completed tasks are shown struck through
- **Validated forms** — a Django `ModelForm` with a date picker and inline
  error messages instead of raw `request.POST` handling
- **Safe state changes** — complete/delete require POST (with CSRF tokens),
  so a stray link visit or crawler cannot mutate data
- **Demo seed command** — one command creates generic sample tasks
- **Django admin** — `Task` is registered for inspection/management
- **Tests** — model and view tests covering create/list/edit/complete/delete,
  overdue logic, ordering, invalid input, and 404/405 behaviour

## Tech stack

- Python 3.11+
- Django 5.2 (pinned in `requirements.txt`)
- SQLite (default Django database; created locally by migrations)
- Server-rendered HTML templates with inline CSS (no JavaScript build step)

## Setup

```bash
git clone https://github.com/mint-dongle/Study-Planner.git
cd Study-Planner

python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo      # optional: generic demo tasks
python manage.py runserver
```

Then open <http://127.0.0.1:8000/>.

The database file (`db.sqlite3`) is **not** committed — `migrate` creates it
locally, and `seed_demo` (idempotent) fills it with sample tasks if wanted.

### Configuration

Settings read from environment variables, with development-only defaults:

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | insecure dev placeholder | Django secret key — **set a real random value for any deployment** |
| `DJANGO_DEBUG` | `true` | Set to `false` in production |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated hostnames |

See `.env.example` for a template. Never commit a real secret key.

### Tests

```bash
python manage.py check
python manage.py test
```

10 tests cover the model (string representation, overdue logic, ordering)
and the views (list, add, invalid add, edit, complete, delete, POST-only
enforcement, 404).

## Project structure

```text
Study-Planner/
├── manage.py
├── requirements.txt
├── .env.example
├── StudyPlanner/          # project config
│   ├── settings.py        # env-driven SECRET_KEY / DEBUG / ALLOWED_HOSTS
│   └── urls.py            # routes: home, add, edit, complete, delete, admin
├── planner/               # the app
│   ├── models.py          # Task model (+ is_overdue, ordering)
│   ├── forms.py           # TaskForm (ModelForm)
│   ├── views.py           # home / add / edit / complete / delete
│   ├── admin.py
│   ├── tests.py
│   ├── migrations/
│   └── management/commands/seed_demo.py
├── templates/
│   ├── home.html          # task list
│   ├── add_task.html
│   └── edit_task.html
└── docs/screenshots/
```

## Limitations

- **No user accounts.** This is a single-user, local demo: anyone who can
  reach the server sees and can modify the same task list. Do not deploy it
  publicly as-is.
- No reminders/notifications, categories beyond free-text subject, search,
  or pagination — deliberately kept to core CRUD scope.
- SQLite and the dev server are for local use, not production hosting.

## Future work

- User authentication (Django auth) with per-user task lists
- Due-date reminders (email/push) and a "due this week" view
- Subject filtering/search and task priorities
- Deployment with `DEBUG=false`, a real `DJANGO_SECRET_KEY`, and a
  production database/host

## Author

Souvik Swayang Prakash — [github.com/mint-dongle](https://github.com/mint-dongle)
