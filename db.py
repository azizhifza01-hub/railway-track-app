import pyodbc
from pymongo import MongoClient

def get_sql_connection():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=RailwayDB;"
        "UID=sa;"
        "PWD=hifzaaziz"
    )
    return conn

MONGO_URI = "mongodb+srv://azizhifza01_db_user:Daijin888@cluster0.6t2nzni.mongodb.net/"
mongo_client = MongoClient(MONGO_URI)
mongo_db = mongo_client["RailwayDB"]
complaints_collection = mongo_db["complaints"]
