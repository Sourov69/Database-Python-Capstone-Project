import os
from dotenv import load_dotenv
from db import MysqlDatabase
import pandas as pd

load_dotenv()

db = MysqlDatabase(
    host="localhost",
    user = "root",
    password = os.getenv("DATABASE_PASSWORD"),
    database = "doctor_scraper"
)

## Check Connection
db.check_connection()

## Show all existing database
databases = pd.DataFrame(db.show_databases())
# print(databases)

## Show all existing tables for selected database
tables = pd.DataFrame(db.show_all_tables("sales"))
print(tables)