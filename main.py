import psycopg
from faker import Faker

# DB_URL = "postgresql://@localhost:5432/"
DB_URL = "postgresql://myapp:change-me@localhost:5432/myapp"

fake = Faker()

sentences = [(fake.sentence(),) for _ in range(1000)]

with psycopg.connect(DB_URL) as conn:
    with conn.cursor() as cur:
        cur.executemany(
            "INSERT INTO notes (content) VALUES (%s);",
            sentences
        )
    conn.commit()

print("Successfully inserted 1,000 rows into the notes table!")
                    
