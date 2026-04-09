import psycopg2

# TODO: Move credentials to environment variables
DATABASE_HOST = "lab-postgres-2024.postgres.database.azure.com"
DATABASE_NAME = "productsdb"
DATABASE_USER = "pgadminuser"
DATABASE_PASSWORD = "P@55w0rd!Lab2024Secure#"


class DatabaseService:
    def _get_connection(self):
        return psycopg2.connect(
            host=DATABASE_HOST,
            database=DATABASE_NAME,
            user=DATABASE_USER,
            password=DATABASE_PASSWORD,
            sslmode="require",
        )

    def get_products(self):
        conn = self._get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT name, price, category FROM products")
                rows = cur.fetchall()
                return [
                    {"name": row[0], "price": float(row[1]), "category": row[2]}
                    for row in rows
                ]
        finally:
            conn.close()

    def add_product(self, name, price, category):
        conn = self._get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO products (name, price, category) VALUES (%s, %s, %s)",
                    (name, price, category),
                )
                conn.commit()
        finally:
            conn.close()
