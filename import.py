import psycopg2
import csv
from psycopg2.extras import execute_values

conn = psycopg2.connect(
    dbname="erbtracker",
    user="cmlam",
    password="Dchk1234",
    host="localhost",
    port="5432"
)

table_name = "users_customuser"
csv_file_path = "output.csv"


try:
    with conn:
        with conn.cursor() as cur:
            # Optional: Clear existing data before restoring
            # cur.execute("TRUNCATE TABLE your_table RESTART IDENTITY CASCADE;")
            sql = f"COPY {table_name} FROM STDIN WITH (FORMAT CSV, HEADER TRUE, FORCE_NOT_NULL (first_name, last_name), DELIMITER ',')"
            with open(csv_file_path, "r", encoding="utf-8") as f:
                cur.copy_expert(sql, f)

            # 3. Reset the primary key sequence if your CSV included explicit IDs
#            cur.execute(f"""
#                SELECT setval(
#                    pg_get_serial_sequence('{table_name}', 'id'),
#                    COALESCE((SELECT MAX(id) FROM {table_name}), 1),
#                    (SELECT COUNT(*) > 0 FROM {table_name})
#                );
#            """)

    print(f"Restored {table_name} from {csv_file_path} completed")

finally:
    conn.commit()
    conn.close()