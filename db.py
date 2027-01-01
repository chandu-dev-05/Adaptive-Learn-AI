import os
import sqlite3

DATABASE_URL = os.getenv("DATABASE_URL")
MYSQL = os.getenv("MYSQL_HOST")


def run(sql, args=()):
    if DATABASE_URL:
        import psycopg
        from psycopg.rows import dict_row

        con = psycopg.connect(DATABASE_URL, row_factory=dict_row)
        sql = sql.replace("?", "%s")

    elif MYSQL:
        import pymysql

        con = pymysql.connect(
            host=MYSQL,
            port=int(os.getenv("MYSQL_PORT", "4000")),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DB", "adaptivelearn"),
            cursorclass=pymysql.cursors.DictCursor,
            ssl_ca=os.path.join(os.path.dirname(__file__), "isrgrootx1.pem"),
            ssl_verify_cert=True,
            ssl_verify_identity=True
        )
        sql = sql.replace("?", "%s")

    else:
        con = sqlite3.connect(os.getenv("SQLITE_PATH", "learn.db"))
        con.row_factory = sqlite3.Row

    try:
        cur = con.cursor()
        cur.execute(sql, args)

        if cur.description:
            rows = [dict(r) for r in cur.fetchall()]
        else:
            rows = []

        con.commit()
        return rows

    finally:
        con.close()


def init():
    if DATABASE_URL:
        run("""
            CREATE TABLE IF NOT EXISTS students (
                email VARCHAR(190) PRIMARY KEY,
                name VARCHAR(100),
                password VARCHAR(255),
                goal VARCHAR(255)
            )
        """)
        run("""
            CREATE TABLE IF NOT EXISTS results (
                email VARCHAR(190),
                concept VARCHAR(20),
                score INT,
                PRIMARY KEY (email, concept)
            )
        """)
        run("""
            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id BIGSERIAL PRIMARY KEY,
                email VARCHAR(190),
                concept VARCHAR(20),
                score INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    elif MYSQL:
        run("""
            CREATE TABLE IF NOT EXISTS students (
                email VARCHAR(190) PRIMARY KEY,
                name VARCHAR(100),
                password VARCHAR(255),
                goal VARCHAR(255)
            )
        """)
        run("""
            CREATE TABLE IF NOT EXISTS results (
                email VARCHAR(190),
                concept VARCHAR(20),
                score INT,
                PRIMARY KEY (email, concept)
            )
        """)
        run("""
            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id BIGINT PRIMARY KEY AUTO_INCREMENT,
                email VARCHAR(190),
                concept VARCHAR(20),
                score INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    else:
        run("""
            CREATE TABLE IF NOT EXISTS students (
                email VARCHAR(190) PRIMARY KEY,
                name VARCHAR(100),
                password VARCHAR(255),
                goal VARCHAR(255)
            )
        """)
        run("""
            CREATE TABLE IF NOT EXISTS results (
                email VARCHAR(190),
                concept VARCHAR(20),
                score INT,
                PRIMARY KEY (email, concept)
            )
        """)
        run("""
            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email VARCHAR(190),
                concept VARCHAR(20),
                score INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
