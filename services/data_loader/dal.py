import os

import pandas as pd
import mysql.connector
from mysql.connector import Error


def connection(func):
    def wrapper(self, *args, **kwargs):
        connection, cursor = None, None
        try:
            connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=3306
            )
            if connection.is_connected():
                print("The connection opened")
                cursor = connection.cursor()
                result = func(self, cursor, *args, **kwargs)
                connection.commit()
                return result
        except Error as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if cursor:
                cursor.close()
                print("The Cursor Closed")
            if connection and connection.is_connected():
                connection.close()
                print("The Connection Closed")

    return wrapper


class Dal:
    def __init__(self, _host = "mysql-nbjo460-dev.apps.rm3.7wse.p1.openshiftapps.com", _user = "root" , _password = "K05cE28VqHtKn2gu", _database = "sampledb"):
        self.host = os.getenv("host", "localhost")
        self.user = os.getenv("username")
        self.password = os.getenv("password")
        self.database = os.getenv("database")
        self.table = os.getenv("table", "data")


    @connection
    def create_table(self, cursor):
        self.use_db(cursor)

        query = f"""CREATE TABLE IF NOT EXISTS agents (
        id INT AUTO_INCREMENT PRIMARY KEY,
        codeName VARCHAR(255),
        realName VARCHAR(255),
        location VARCHAR(255),
        status VARCHAR(50),
        missionsCompleted INT);
        """
        cursor.execute(query)
        return {"success": True}

    @connection
    def get_agents(self, cursor):
        self.use_db(cursor)
        query = f"SELECT * FROM `{self.table}`"
        cursor.execute(query)
        result = cursor.fetchall()
        if result:
            df = pd.DataFrame(result)
            df.columns = [col[0] for col in cursor.description]  # שמות העמודות
            return df
        else:
            return None
    @connection
    def add_agent(self, cursor):
       self.use_db(cursor)
       query=f"""INSERT INTO `{self.table}` (codeName, realName, location, status, missionsCompleted) VALUES ("code", "real", "location","status",1)"""
       cursor.execute(query)

    def use_db(self, cursor):
        query = F"USE {self.database};"
        cursor.execute(query)

