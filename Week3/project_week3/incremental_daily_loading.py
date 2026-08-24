import csv
import psycopg2
from pathlib import Path

conn = psycopg2.connect(
    host="localhost",
    database="ride_share",
    user="postgres",
    password="admin",
    port="5432"
)

cur = conn.cursor()

print("Connected to database")

data_folder = Path("data")

files = sorted(data_folder.glob("rides_*.csv"))

print("Files found:")

for file in files:
    print(file.name)

for file in files:
    filename = file.name

    cur.execute(
        "SELECT 1 FROM processed_files WHERE filename = %s",
        (filename,)
    )

    already_processed = cur.fetchone()

    if already_processed:

        print(f"Skipping {filename} - already processed")
    else:
        print(f"New file found: {filename}")

        with open(file, "r", newline="", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file)

            next(reader)

            row_count = 0

            for row in reader:
                ride_id = row[0]
                driver_name = row[1]
                passenger_name = row[2]
                pickup_city = row[3]
                dropoff_city = row[4]
                fare_amount = row[5]
                ride_distance_km = row[6]
                ride_status = row[7]
                requested_at = row[8]
                completed_at = row[9]
                rating = row[10]
                payment_method = row[11]

                completed_at = completed_at if completed_at else None
                rating = rating if rating else None
                payment_method = payment_method if payment_method else None

                cur.execute(
                    """
                    INSERT INTO rides (
                        ride_id,
                        driver_name,
                        passenger_name,
                        pickup_city,
                        dropoff_city,
                        fare_amount,
                        ride_distance_km,
                        ride_status,
                        requested_at,
                        completed_at,
                        rating,
                        payment_method
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        ride_id,
                        driver_name,
                        passenger_name,
                        pickup_city,
                        dropoff_city,
                        fare_amount,
                        ride_distance_km,
                        ride_status,
                        requested_at,
                        completed_at,
                        rating,
                        payment_method
                    )
                )

                row_count += 1

            print(f"Loaded {row_count} rows from {filename}")

            cur.execute(
                """
                INSERT INTO processed_files (filename, row_count)
                VALUES (%s, %s)
                """,
                (filename, row_count)
            )

            conn.commit()

            print(f"Recorded {filename} as processed")
cur.close()
conn.close()

print("Database connection closed")

