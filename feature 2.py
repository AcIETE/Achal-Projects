import pandas as pd
import mysql.connector
import warnings

warnings.filterwarnings('ignore')

# Connect to the database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Achal@123",
    database="businessmanagement",
    auth_plugin="mysql_native_password"
)

cursor = conn.cursor()
# Query financial data from the database
query = "SELECT Date, Revenue, Expenses FROM Financials"
df = pd.read_sql(query, conn)

# Calculate the financial forecast
forecasted_revenue = df['Revenue'].sum() + (df['Revenue'].mean() - df['Expenses'].mean())
print(f"Forecasted Revenue: ${forecasted_revenue:.2f}")

# Close the database connection
conn.close()

