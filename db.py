import mysql.connector
from mysql.connector import Error


class MysqlDatabase:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        
        # Making the connection with mysql
        self.conn = mysql.connector.connect(
            host= self.host,
            user = self.user,
            password = self.password,
            database = self.database
        )

        self.cursor = self.conn.cursor(dictionary=True)
    

    ## Checking Database Connection
    def check_connection(self):
        if self.conn.is_connected():
            print("Connection OK!")
        else:
            print("Failed to connect")

    # Show all existed Databased
    def show_databases(self):
        query = """
            SHOW DATABASES;
        """
        self.cursor.execute(query)
        databases = self.cursor.fetchall()
        
        return databases
    
    ## Show all tables for a particular database
    def show_all_tables(self, database_name):
        query = f"SHOW TABLES FROM `{database_name}`;"
        self.cursor.execute(query)
        tables = self.cursor.fetchall()
        return tables

    ## close database connection when work is done
    def close_connection(self):
        self.cursor.close()
        self.conn.close()