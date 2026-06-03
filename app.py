from flask import Flask, render_template, request, redirect, session, send_file
import pandas as pd
import smtplib

app = Flask(__name__)

app.secret_key = "cybershield_secret_key"

SENDER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = ""


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "admin123":

            session["user"] = username
            return redirect("/")

        return "Invalid Credentials"

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")


@app.route("/export")
def export():

    if "user" not in session:
        return redirect("/login")

    df = pd.DataFrame(
        [
            [2, "user2", 500, 5000],
            [4, "user4", 1000, 12000],
            [5, "hacker1", 3500, 80000],
            [6, "hacker2", 4500, 120000]
        ],
        columns=[
            "id",
            "username",
            "query_count",
            "data_downloaded"
        ]
    )

    df.to_csv(
        "Suspicious_Users.csv",
        index=False
    )

    return send_file(
        "Suspicious_Users.csv",
        as_attachment=True
    )


@app.route("/")
def home():

    if "user" not in session:
        return redirect("/login")

    data = [
        [2, "user2", 500, 5000],
        [4, "user4", 1000, 12000],
        [5, "hacker1", 3500, 80000],
        [6, "hacker2", 4500, 120000]
    ]

    updated_data = []

    for row in data:

        if row[3] > 100000:
            threat = "HIGH"
            score = "98%"

            try:

                message = f"""
Subject: CyberShield AI Alert

HIGH Threat User Detected

User: {row[1]}
Downloaded Data: {row[3]}
Threat Level: HIGH
"""

                if APP_PASSWORD:

                    server = smtplib.SMTP(
                        "smtp.gmail.com",
                        587
                    )

                    server.starttls()

                    server.login(
                        SENDER_EMAIL,
                        APP_PASSWORD
                    )

                    server.sendmail(
                        SENDER_EMAIL,
                        SENDER_EMAIL,
                        message
                    )

                    server.quit()

            except Exception:
                pass

        elif row[3] > 50000:
            threat = "MEDIUM"
            score = "82%"

        else:
            threat = "LOW"
            score = "35%"

        updated_data.append(
            list(row) + [threat, score]
        )

    data = updated_data

    total_suspicious = len(data)
    total_users = 4

    return render_template(
        "index.html",
        data=data,
        total_users=total_users,
        total_suspicious=total_suspicious,
        users=[row[1] for row in data],
        downloads=[row[3] for row in data]
    )


if __name__ == "__main__":
    app.run(debug=False)