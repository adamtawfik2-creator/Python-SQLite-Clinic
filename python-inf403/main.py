#!/usr/bin/python3

from utils import db
from menu import *
import sqlite31

def mise_a_jour_bd(conn, sql_file_path):
    with open(sql_file_path, 'r') as f:
        sql_script = f.read()
    queries = sql_script.split(';')
    cursor = conn.cursor()
    try:
        for query in queries:
            if query.strip():
                cursor.execute(query)
        conn.commit()
    except sqlite3.IntegrityError as e:
        print("An integrity error occurred:", e)
        conn.rollback()

def main():
    conn = sqlite3.connect('your_database.db')
    try:
        mise_a_jour_bd(conn, "data/voile_creation.sql")
        db.mise_a_jour_bd(conn, "data/voile_inserts_ok.sql")
        principale(conn)
    finally:
        conn.close()

if __name__ == '__main__':
    main()

