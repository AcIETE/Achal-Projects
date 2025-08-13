import mysql.connector

# Connect to the database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Achal@123",
    database="businessmanagement",
    auth_plugin="mysql_native_password"
)

# Function to add a customer
def add_customer(first_name, last_name, email):
    cursor = conn.cursor()
    insert_query = "INSERT INTO Customers (FirstName, LastName, Email) VALUES (%s, %s, %s)"
    data = (first_name, last_name, email)
    cursor.execute(insert_query, data)
    conn.commit()
    cursor.close()
    print("Customer added successfully.")

# Function to get customer information
def get_customer_info(customer_id):
    cursor = conn.cursor()
    select_query = "SELECT * FROM Customers WHERE CustomerID = %s"
    data = (customer_id,)
    cursor.execute(select_query, data)
    customer = cursor.fetchone()
    cursor.close()
    if customer:
        print(f"Customer ID: {customer[0]}\nName: {customer[1]} {customer[2]}\nEmail: {customer[3]}")
    else:
        print("Customer not found.")

# Example usage
add_customer("John", "Doe", "john@example.com")
get_customer_info(1)

# Close the database connection
conn.close()
