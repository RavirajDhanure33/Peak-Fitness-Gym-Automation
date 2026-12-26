import gspread
import pandas as pd

# Connect Google Sheets
client = gspread.service_account(
    filename="credentials.json"
)

spreadsheet = client.open(
    "Peak Fitness - Membership Registration (Responses)"
)

sheet = spreadsheet.get_worksheet(0)

# Read membership data
df = pd.DataFrame(sheet.get_all_records())
df.columns = df.columns.str.strip()
print(df.columns.tolist())
print(df[["Remaining Days", "Remaining Days 2"]])
# Convert Remaining Days into numbers
df["Remaining Days"] = pd.to_numeric(
    df["Remaining Days"], errors="coerce"
)

# Find expired memberships
expired = df[df["Remaining Days"] < 0]

# Find memberships expiring within 7 days
expiring_soon = df[
    (df["Remaining Days"] >= 0) &
    (df["Remaining Days"] <= 7)
]

# Display results
print("Expired Memberships:")
print(expired[["Member Name", "Remaining Days"]])

print("\nExpiring Within 7 Days:")
print(expiring_soon[["Member Name", "Remaining Days"]])

print("\nTotal Expired:", len(expired))
print("Total Expiring Soon:", len(expiring_soon))