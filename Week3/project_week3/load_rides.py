import csv
import psycopg2
from pathlib import Path

conn=psycopg2.connect(
host="localhost",
database="ride_share",
user="postgres",
password="admin",
port="5432"
)

cur=conn.cursor()
print("connected to database")

cur.execute("TRUNCATE table rides")
conn.commit()
print("Rides table truncated")

with open("data/rides.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    next(reader)  # skip the header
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
    
            # print("Reading row:", row)
    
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
conn.commit()

print("Data loaded successfully")

cur.close()
conn.close()

print("Database connection closed")



      

    


   



    