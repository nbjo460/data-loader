import pandas as pd
import mysql.connector
from mysql.connector import Error


class Dal:
    def __init__(self, _host = "mysql-nbjo460-dev.apps.rm3.7wse.p1.openshiftapps.com", _user = "user2JP" , _password = "ywv62l78MVIhkoy2", _database = "sampledb"):
        self.host = _host
        self.user = _user
        self.password = _password
        self.database = _database

    def connection(self, func):
        def wrapper(*args, **kwargs):
            connection, cursor = None, None
            try:
                connection = mysql.connector.connect(
                    host = self.host,
                    user = self.user,
                    password = self.user,
                    database = self.database)
                if connection.is_connected():
                    print("The connection opened")
                    cursor = connection.cursor()
                    result = func(self, cursor ,*args, **kwargs)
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

    @connection
    def create_table(self, cursor):
        query = f"""USE {self.database};\n
                 CREATE TABLE IF NOT EXISTS agents (
        id INT AUTO_INCREMENT PRIMARY KEY,
        codeName VARCHAR(255),
        realName VARCHAR(255),
        location VARCHAR(255),
        status VARCHAR(50),
        missionsCompleted INT);
        """
        cursor.execute(query)

    @connection
    def get_agents(self, cursor):
        query = "SELECT * FROM `agents`"
        cursor.execute(query)
        result = cursor.fetchall()
        if result:
            df = pd.DataFrame(result.fetchall())
            df.columns = result.keys()
            return df
        else:
            return None

