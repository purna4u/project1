# River Church CRM

A minimal church CRM prototype built with Flask. The app demonstrates key areas like member management, financial tracking, a dashboard overview, and a static settings page.

## Features
- Dashboard cards for member counts and giving totals
- Member list with add/delete actions
- Financial page to log weekly tithes and offerings and view history
- Placeholder settings section for organization details

## Getting started
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the development server:
   ```bash
   flask --app app run --debug
   ```
3. Open http://127.0.0.1:5000 to explore the dashboard, members, financial, and settings areas.

> Note: Data is stored in memory for demo purposes. Restarting the server will reset it.
