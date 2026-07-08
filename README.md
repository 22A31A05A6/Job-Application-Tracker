# Job Application Tracker

A full-stack Django web app for tracking job applications, companies, statuses,
deadlines, and interview progress — matching the project description on your resume.

**Stack:** Python, Django, SQLite, HTML, CSS, JavaScript

## Features

- Full CRUD for **Companies** and **Job Applications**
- Track role, status (Wishlist → Applied → Interview stages → Offer/Rejected/etc.),
  application date, deadline, salary range, location, remote flag, notes
- Log **interview rounds** per application (phone screen, technical, onsite, etc.)
  with interviewer and feedback
- Live **search & filtering** (by keyword, status, remote/on-site) with AJAX partial
  page updates — no full reload as you type or change filters
- **Inline status updates** directly from the dashboard table (dropdown → instant save)
- Dashboard stat cards showing counts per status
- Django admin panel for quick data management
- Responsive layout, clean custom CSS (no framework dependency)

## Project structure

```
job_tracker_project/      Django project settings & root URLs
tracker/                  Main app
  models.py               Company, JobApplication, InterviewRound
  views.py                Dashboard, CRUD views, AJAX endpoints
  forms.py                ModelForms for applications, companies, interview rounds
  urls.py                 App routes
  admin.py                Django admin registration
  templates/tracker/      HTML templates
  static/tracker/         CSS + JavaScript
  templatetags/           Custom `get_item` template filter
manage.py                 Django CLI entry point
requirements.txt          Python dependencies
```

## Setup & run locally

1. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations** (creates the SQLite database):
   ```bash
   python manage.py migrate
   ```

4. **(Optional) Create an admin user**:
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the dev server**:
   ```bash
   python manage.py runserver
   ```

6. Open **http://127.0.0.1:8000/** in your browser.
   The admin panel is at **http://127.0.0.1:8000/admin/**.

## Notes

- The database starts empty — add a Company first, then create Job Applications
  against it (or use the Django admin to bulk-add data).
- All search/filter/sort happens server-side via Django ORM querysets; the
  JavaScript layer just re-fetches an HTML partial (`_application_table.html`)
  and swaps it in, so it works even without JS (as a normal form submit / page reload).
