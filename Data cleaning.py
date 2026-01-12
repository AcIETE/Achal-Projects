import pandas as pd

# Load the dataset
file_path = "Customer_support_data.csv"  # update with your file path
df = pd.read_csv(file_path)

# Make a copy for cleaning
df_clean = df.copy()

# Drop irrelevant identifier columns
drop_cols = ["Unique id", "Order_id", "order_date_time", "Agent_name", "Supervisor", "Manager"]
df_clean = df_clean.drop(columns=drop_cols, errors="ignore")

# Fill numeric columns with median
for col in df_clean.select_dtypes(include=["float64", "int64"]).columns:
    if df_clean[col].isnull().sum() > 0:
        df_clean[col] = df_clean[col].fillna(df_clean[col].median())

# Fill categorical columns with mode (most frequent value)
for col in df_clean.select_dtypes(include=["object"]).columns:
    if df_clean[col].isnull().sum() > 0:
        df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0])

# Check if any missing values remain
print("Remaining missing values:\n", df_clean.isnull().sum())

# Save the cleaned file
output_path = "Customer_support_data_cleaned.csv"
df_clean.to_csv(output_path, index=False)

print(f"✅ Cleaned dataset saved as: {output_path}")


