import psycopg2

conn = psycopg2.connect(
    dbname="erbtracker",
    user="cmlam",
    password="Dchk1234",
    host="localhost",
    port="5432"
)

query = "SELECT * FROM users_customuser"
copy_sql = f"COPY ({query}) TO STDOUT WITH CSV HEADER"

with conn.cursor() as cur, open("output.csv", "w", encoding="utf-8") as f:
    cur.copy_expert(copy_sql, f)
    # CASCADE also clears tables with foreign-key references to this table
    cur.execute("TRUNCATE TABLE users_customuser RESTART IDENTITY CASCADE;")
conn.commit()
conn.close()
print("Export csv file completed")