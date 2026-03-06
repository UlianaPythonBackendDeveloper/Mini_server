from fastapi import FastAPI
import sqlite3
from datetime import datetime
app = FastAPI()

RATE_PHP_TO_RUB = 1.3

def init_db():
    conn = sqlite3.connect('history.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            peso REAL,
            rubles REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()
    
init_db()

@app.get('/')
def read_root():
    return {"status": "Online", "location": "Boracay", "message": "Server is running!"}

@app.get("/convert/{peso}")
def convert_currency(peso: float):
    rubles = round(peso * RATE_PHP_TO_RUB, 2)
    conn = sqlite3.connect('history.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO conversions (peso, rubles, timestamp) VALUES (?, ?, ?)', 
                   (peso, rubles, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()
    return {
        "input_peso": peso,
        "rate" : RATE_PHP_TO_RUB,
        "result_rubles": rubles,
        "engine":"Python Mechanic v1.0"
    }
@app.get("/hello/{name}")
def hello_Barocay(name:str):
    return {"message":f"Привет, {name}, наслождайся Барокаем!"}

@app.get("/history/search")
def search_history(item_id: str):
    conn = sqlite3.connect('history.db')
    cursor = conn.cursor()
    
    query = f"SELECT * FROM conversions WHERE id = ? (item_id))"
    print(f"Выполняю запрос: {query}")
    
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return {"result":result}