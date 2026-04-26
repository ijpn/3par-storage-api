from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2, os
from decimal import Decimal
import datetime

app = FastAPI(title="3PAR Storage API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def serialize(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    if isinstance(obj, (datetime.date, datetime.datetime)):
        return str(obj)
    return obj

@app.get("/")
def root():
    return {"status": "ok", "service": "3PAR Storage API"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/snr")
def get_snr():
    conn = psycopg2.connect(os.environ["DATABASE_URL"], sslmode="require")
    cur = conn.cursor()
    cur.execute("SELECT * FROM snr ORDER BY id DESC")
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    conn.close()
    return [dict(zip(cols, [serialize(v) for v in row])) for row in rows]
