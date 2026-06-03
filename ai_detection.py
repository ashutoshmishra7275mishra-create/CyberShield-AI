import pandas as pd
import mysql.connector
from sklearn.ensemble import IsolationForest

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ashutosh7275",
    database="dataleak"
)

cursor = conn.cursor()

cursor.execute("""
SELECT username, query_count, data_downloaded
FROM user_logs
""")

rows = cursor.fetchall()

df = pd.DataFrame(
    rows,
    columns=["username", "query_count", "data_downloaded"]
)

model = IsolationForest(
    contamination=0.2,
    random_state=42
)

df["anomaly"] = model.fit_predict(
    df[["query_count", "data_downloaded"]]
)

print("\n=== AI Detection Results ===\n")
print(df)
suspicious = df[df["anomaly"] == -1]

print("\n=== Suspicious Users ===\n")
print(suspicious)

for index, row in suspicious.iterrows():

    if row["data_downloaded"] > 100000:
        threat = "HIGH"

    elif row["data_downloaded"] > 50000:
        threat = "MEDIUM"

    else:
        threat = "LOW"

    print(
        f"User: {row['username']} | Threat Level: {threat}"
    )

conn.close()
print("\n=== Suspicious Users ===\n")
print(df[df["anomaly"] == -1])

conn.close()