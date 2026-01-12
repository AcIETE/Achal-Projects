import pandas as pd
# Load the cleaned dataset
file_path = "Customer_support_data_cleaned.csv"  # update if needed
df_clean = pd.read_csv(file_path)

# Identify categorical (string) columns
categorical_cols = df_clean.select_dtypes(include=["object"]).columns.tolist()
print("Categorical columns:", categorical_cols)

# Apply One-Hot Encoding
df_encoded = pd.get_dummies(df_clean, columns=categorical_cols, drop_first=True)

# Save the encoded dataset
output_path = "Customer_support_data_encoded.csv"
df_encoded.to_csv(output_path, index=False)

print(f"✅ Encoded dataset saved as: {output_path}")
print("Shape before encoding:", df_clean.shape)
print("Shape after encoding:", df_encoded.shape)
