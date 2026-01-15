from fastapi import FastAPI
import pymysql

app = FastAPI()

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="root",
        database="arjun_db",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.get("/dashboard/{user_id}")
def get_dashboard(user_id: int):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    SELECT 
        u.username,
        u.mobile,
        u.city,
        a.account_status,
        a.balance,
        t.txn_type,
        t.amount,
        t.txn_date
    FROM user_details u
    LEFT JOIN account_details a ON u.user_id = a.user_id
    LEFT JOIN transaction_history t ON u.user_id = t.user_id
    WHERE u.user_id = %s
    """

    cur.execute(query, (user_id,))
    data = cur.fetchall()
    conn.close()

    return data
