import pywhatkit as kit
import gspread
import pandas as pd
import re

# Connect Google Sheets
client = gspread.service_account(
    filename="credentials.json"
)

spreadsheet = client.open(
    "Peak Fitness - Membership Registration (Responses)"
)

sheet = spreadsheet.get_worksheet(0)

# Read data
df = pd.DataFrame(sheet.get_all_records())
df.columns = df.columns.str.strip()
# Remove empty member rows
df = df[
    df["Member Name"].fillna("").astype(str).str.strip() != ""
]
# Automatically fill all blank WhatsApp statuses
for index, row in df.iterrows():

    status = str(row["WhatsApp Sent Status"]).strip().lower()

    if status in ["", "nan", "none"]:
        sheet.update_cell(index + 2, 12, "Pending")
        df.at[index, "WhatsApp Sent Status"] = "Pending"

        print("Pending added:", row["Member Name"])

df["Remaining Days 2"] = pd.to_numeric(
    df["Remaining Days 2"], errors="coerce"
)

# Reminder counter
count = 0
pending_count = 0

for index, row in df.iterrows():

    name = row["Member Name"]
    days = row["Remaining Days 2"]

    consent = str(
        row["WhatsApp Reminder Consent"]
    ).strip().lower()

    status = str(
        row["WhatsApp Sent Status"]
    ).strip().lower()

    # NEW: Automatically update blank status
    if status in ["", "nan", "none"]:
        sheet.update_cell(index + 2, 12, "Pending")
        status = "pending"
        pending_count += 1
        print("Pending status added:", name)

    # Check consent
    if consent != "yes":
        continue

    # Prevent duplicate messages
    if status == "sent":
        continue

    if pd.isna(days):
        continue

    # Generate reminder
    if days < 0:
        message = (
            f"Hello {name}, your Peak Fitness "
            "membership has expired. "
            "Please renew your membership."
        )

    elif days <= 7:
        message = (
            f"Hello {name}, your Peak Fitness "
            f"membership expires in {int(days)} days. "
            "Please renew your membership."
        )

    else:
        continue

    # Validate Indian mobile number
    phone = re.sub(
        r"\D", "", str(row["WhatsApp Number"])
    )

    if len(phone) == 10:
        phone = "91" + phone

    if len(phone) != 12 or not phone.startswith("91"):
        print("Invalid phone number:", name)
        continue

    phone = "+" + phone

    print(message)

    approval = input(
        "Send this reminder? (yes/no): "
    )

    if approval.lower().strip() != "yes":
        continue

    try:
        kit.sendwhatmsg_instantly(
            phone,
            message,
            wait_time=25,
            tab_close=False
        )

        confirmed = input(
            "Message sent successfully? (yes/no): "
        )

        if confirmed.lower().strip() == "yes":
            sheet.update_cell(index + 2, 12, "Sent")
            count += 1
            print("Reminder status updated:", name)

    except Exception as e:
        print("Error:", e)

print("New Pending Statuses:", pending_count)
print("Total Confirmed Reminders:", count)