import gspread
import pandas as pd

# Step 1: Authenticate Google account
client = gspread.service_account(
    filename="credentials.json"
)

# Step 2: Open Google Sheet
spreadsheet = client.open(
    "Peak Fitness - Membership Registration (Responses)"
)

# Step 3: Select worksheet
sheet = spreadsheet.get_worksheet(0)

# Step 4: Read all records
data = sheet.get_all_records()

# Step 5: Convert into Pandas DataFrame
df = pd.DataFrame(data)

# Step 6: Display results
print("Google Sheets connected successfully!")

print("\nGym Membership Records:")
print(df)

print("\nTotal Records:", len(df))