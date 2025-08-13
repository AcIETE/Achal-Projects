import mysql.connector
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Connect to MySQL database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Achal@123",
    database="businessmanagement",
    auth_plugin="mysql_native_password"
)

# Create a cursor object
cursor = mydb.cursor()

# Execute SQL query to fetch data
sql_query = "SELECT * FROM sales"
cursor.execute(sql_query)

# Fetch all rows from cursor
data = cursor.fetchall()

# Create a Pandas DataFrame from the fetched data
df = pd.DataFrame(data, columns=["column1", "column2", "column3"])

# Print the DataFrame
print(df)

# Plot a bar chart of the number of rows in each column
plt.bar(df.columns, df.shape[0])
plt.xlabel("Column")
plt.ylabel("Number of rows")
plt.title("Number of rows in each column of my_table")
plt.show()

# Close the database connection
mydb.close()
