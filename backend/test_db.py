import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="crud_products",
        user="postgres",
        password="postgres"
    )

    print("✅ Conexión exitosa")
    conn.close()

except Exception as e:
    print("❌ Error:")
    print(e)