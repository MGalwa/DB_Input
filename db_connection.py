import sqlite3  # Import sqlite3 for database operations

class DBConnection:
    def __init__(self, db_name):
        self.db_name = db_name  # Store the database name
        self.conn = sqlite3.connect(self.db_name)  # Connect to the SQLite database
        self.cursor = self.conn.cursor()  # Create a cursor for executing SQL commands

    def create_table(self, table_name):
        # Create the appropriate table if it does not exist
        if table_name == 'Feed_News':  # If the table is Feed_News
            table_sql = '''
            CREATE TABLE IF NOT EXISTS Feed_News (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Unique ID for each record
                text TEXT NOT NULL,                    -- News text
                city TEXT NOT NULL,                    -- City for the news
                publish_date DATE NOT NULL             -- Publish date
            )
            '''
        elif table_name == 'Feed_Private_Ad':  # If the table is Feed_Private_Ad
            table_sql = '''
            CREATE TABLE IF NOT EXISTS Feed_Private_Ad (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Unique ID for each record
                text TEXT NOT NULL,                    -- Ad text
                expire_date DATE NOT NULL              -- Expiration date
            )
            '''
        elif table_name == 'Feed_Book_Review':  # If the table is Feed_Book_Review
            table_sql = '''
            CREATE TABLE IF NOT EXISTS Feed_Book_Review (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Unique ID for each record
                text TEXT NOT NULL,                    -- Book review text
                rate INTEGER NOT NULL,                 -- Book rating
                publish_date DATE NOT NULL             -- Publish date
            )
            '''
        else:
            raise ValueError("Unknown table name")  # Raise error if table name is not recognized
        self.cursor.execute(table_sql)  # Execute the SQL to create the table
        self.conn.commit()  # Commit the changes to the database

    def insert_row(self, table, data):
        # Insert a new row into the specified table if it is not a duplicate
        if self.record_exists(table, data):  # Check if the record already exists
            print("Duplicate record detected. Not inserting.")  # Inform about duplicate
            return False  # Do not insert duplicate
        columns = ', '.join(data.keys())  # Get column names from data keys
        placeholders = ', '.join(['?'] * len(data))  # Create placeholders for SQL query
        values = list(data.values())  # Get values from data
        sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"  # Prepare SQL insert statement
        self.cursor.execute(sql, values)  # Execute the insert statement
        self.conn.commit()  # Commit the changes to the database
        print("Record inserted successfully.")  # Inform about successful insertion
        return True  # Return True to indicate success

    def record_exists(self, table, data):
        # Check if a record with the given data already exists in the table
        where_clause = ' AND '.join([f"{k} = ?" for k in data.keys()])  # Build WHERE clause for SQL
        values = list(data.values())  # Get values for WHERE clause
        sql = f"SELECT 1 FROM {table} WHERE {where_clause} LIMIT 1"  # Prepare SQL select statement
        self.cursor.execute(sql, values)  # Execute the select statement
        return self.cursor.fetchone() is not None  # Return True if record exists, False otherwise

    def select_all(self, table):
        # Select and print all records from the specified table
        sql = f"SELECT * FROM {table}"  # Prepare SQL select statement
        self.cursor.execute(sql)  # Execute the select statement
        rows = self.cursor.fetchall()  # Fetch all rows from the result
        for row in rows:  # Iterate over each row
            print(row)  # Print the row

    def close(self):
        self.cursor.close()  # Close the cursor
        self.conn.close()  # Close the database connection