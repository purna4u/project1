from datetime import date
from typing import List, Dict

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Simple in-memory storage for demo purposes
members: List[Dict[str, str]] = [
    {"id": "1", "name": "Pastor Jane", "email": "jane@riverchurch.org", "role": "Pastor"},
    {"id": "2", "name": "Marcus Reed", "email": "marcus@riverchurch.org", "role": "Elder"},
]

weekly_giving: List[Dict[str, str]] = [
    {"week": "2024-06-09", "tithes": "1500", "offering": "450"},
    {"week": "2024-06-16", "tithes": "1650", "offering": "520"},
]


@app.route("/")
def dashboard():
    total_members = len(members)
    total_tithes = sum(float(entry["tithes"]) for entry in weekly_giving)
    total_offering = sum(float(entry["offering"]) for entry in weekly_giving)
    latest_week = weekly_giving[-1]["week"] if weekly_giving else date.today().isoformat()
    return render_template(
        "dashboard.html",
        total_members=total_members,
        total_tithes=total_tithes,
        total_offering=total_offering,
        latest_week=latest_week,
    )


@app.route("/members", methods=["GET", "POST"])
def members_view():
    if request.method == "POST":
        form = request.form
        next_id = str(int(members[-1]["id"]) + 1 if members else 1)
        members.append(
            {
                "id": next_id,
                "name": form.get("name", "").strip() or "Unnamed Member",
                "email": form.get("email", "").strip(),
                "role": form.get("role", "").strip() or "Member",
            }
        )
        return redirect(url_for("members_view"))

    return render_template("members.html", members=members)


@app.route("/members/<member_id>/delete", methods=["POST"])
def delete_member(member_id: str):
    global members
    members = [member for member in members if member["id"] != member_id]
    return redirect(url_for("members_view"))


@app.route("/financial", methods=["GET", "POST"])
def financial_view():
    if request.method == "POST":
        form = request.form
        weekly_giving.append(
            {
                "week": form.get("week", date.today().isoformat()),
                "tithes": form.get("tithes", "0"),
                "offering": form.get("offering", "0"),
            }
        )
        return redirect(url_for("financial_view"))

    total_tithes = sum(float(entry["tithes"]) for entry in weekly_giving)
    total_offering = sum(float(entry["offering"]) for entry in weekly_giving)
    return render_template(
        "financial.html",
        weekly_giving=weekly_giving,
        total_tithes=total_tithes,
        total_offering=total_offering,
    )


@app.route("/settings")
def settings_view():
    return render_template("settings.html")


if __name__ == "__main__":
    app.run(debug=True)
