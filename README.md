# SplitEase — Splitwise Expense Tracker

A Django-based group expense tracker where members can create groups, log shared expenses, split them equally or custom, approve individual shares, edit/delete records, and track payments — built as a full-stack learning project.

## Live Demo

[https://kinchit.pythonanywhere.com/](https://kinchit.pythonanywhere.com/)

## Features

- Session-based authentication with hashed passwords (PBKDF2 via Django's `make_password` / `check_password`)
- Admin and user roles
- Create / join groups via a passkey
- Add expenses with **equal** or **custom** split logic, including validation (split total can't exceed expense amount, no single-person splits)
- Edit and delete expenses (leader-only delete)
- Per-split **approve** checkbox to mark a member's share as confirmed
- Payment logging between members (`Transition` records)
- Leave group (blocked for the group leader, who must delete the group instead)
- `.env`-based secret management, `.gitignore` protecting secrets and local DB
- No-cache middleware + bfcache reload script to prevent stale pages after logout

## Tech Stack

- **Backend:** Django 6.0, Python
- **Frontend:** Django templates (Jinja-style `{% %}` syntax), vanilla CSS/JS
- **Auth:** Django's built-in password hashers, custom session-based login (not `django.contrib.auth`)

## Project Structure

```
Project/
├── Project/            # Django project settings, URLs, WSGI
│   ├── settings.py
│   └── urls.py
├── app/                # Main application
│   ├── models.py
│   ├── views.py
│   ├── middleware.py   # NoCacheMiddleware
│   └── templates/
├── .env                # Local secrets (gitignored)
├── .env.example         # Placeholder template (committed)
├── .gitignore
└── manage.py
```

## Setup

```bash
git clone https://github.com/yourusername/splitwise-expense-tracker.git
cd splitwise-expense-tracker
python -m venv env
env\Scripts\activate        # Windows
pip install django python-decouple
```

Create a `.env` file in the project root:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
```

Then run:
```bash
python manage.py migrate
python manage.py runserver
```

## Entity-Relationship Diagram

```mermaid
erDiagram
    LOGIN ||--o| USERDATA : authenticates
    LOGIN ||--o| ADMIN : authenticates
    USERDATA ||--o{ CREATEGROUP : creates
    USERDATA ||--o{ MEMBERS : joins
    CREATEGROUP ||--o{ MEMBERS : has
    CREATEGROUP ||--o{ EXPENSE : contains
    USERDATA ||--o{ EXPENSE : pays
    EXPENSE ||--o{ EXPENSESPLIT : "split into"
    USERDATA ||--o{ EXPENSESPLIT : owes
    CREATEGROUP ||--o{ TRANSITION : records
    USERDATA ||--o{ TRANSITION : "pays / receives"

    LOGIN {
        string email PK
        string password
        string usertype
    }
    USERDATA {
        int user_id PK
        string nickname
        string address
        string contact
        string upi_id
        string bio
        string email FK
    }
    ADMIN {
        int admin_id PK
        string name
        string email FK
    }
    CREATEGROUP {
        int group_id PK
        int user_id FK
        string group_name
        string passkey
    }
    MEMBERS {
        int member_id PK
        int group_id FK
        int user_id FK
    }
    EXPENSE {
        int expense_id PK
        int group_id FK
        int user_id FK
        string category
        string location
        decimal amount
        string splitwise_type
        datetime time
        boolean is_confirmed
    }
    EXPENSESPLIT {
        int split_id PK
        int expense_id FK
        int user_id FK
        decimal amount
        boolean approved
    }
    TRANSITION {
        int transition_id PK
        int group_id FK
        int user_id FK
        int expense_id FK
        int paid_to FK
        decimal amount
        string payment_method
        string remarks
    }
```

## App Rules (shown in UI)

- 💳 **Record-Only Tracker** — SplitEase tracks manual records; no payment gateway is integrated
- ✏️ **Expenses** — Ensure correct entries to prevent disputes between group members; new expenses appear on top of the list
- 💡 **Personal Dashboards** — Individual split fees are mapped directly to member dashboards
- 🛡️ **Leader Permissions** — Only group creators have rights to delete whole expense records
- 🚪 **Leaving a Group** — Any member can leave a group at any time; leaders must delete the group instead of leaving

## Key Views

| View | Purpose |
|---|---|
| `user_reg` / `admin_reg` | Registration with hashed password storage |
| `login` / `logout` | Session-based auth |
| `create_group1` / `join_group` | Group creation and joining via passkey |
| `add_expense1` | Create expense with equal/custom split logic |
| `edit_expense1` | Edit an expense and one member's split amount |
| `delete_expense` | Leader-only expense deletion |
| `approve_split` | Toggle a member's split approval |
| `payment1` | Log a payment between members |
| `leave_group` | Remove self from a group (blocked for leader) |

## Security Notes

- Passwords are hashed with Django's PBKDF2-based `make_password` — never stored in plaintext
- `SECRET_KEY` and `DEBUG` are loaded from `.env`, excluded from version control
- Login verifies via `check_password()` against the stored hash, not a direct field comparison

## Future Improvements

- Settlement/debt-simplification view (minimum transactions to settle group balances)
- Activity log via Django signals
- Migration to Django Forms for cleaner validation
- Automated test suite (`django.test.TestCase`)

## Author

Kinchit Gupta
