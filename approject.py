import pandas as pd
import keyboard
from datetime import datetime

# Excel file path
excel_file = "attendance.xlsx"

# Branch mapping
branch_mapping = {
    "26A42": "AIML ICP",
    "26A05": "CSE ICP",
    "21A01": "CIVIL",
    "21A02": "EEE",
    "21A03": "MECH",
    "21A04": "ECE",
    "21A05": "CSE REG",
    "21A08": "CHE",
    "21A27": "PETRO",
    "21A42": "AIML REG",
}

# Try to load existing data, else create new DataFrame
try:
    df = pd.read_excel(excel_file)
except FileNotFoundError:
    df = pd.DataFrame(columns=["Roll Number", "Timestamp", "Branch"])

print("✅ Scanner is ready. Scan a barcode to log attendance!")

while True:
    event = keyboard.read_event(suppress=True)
    if event.event_type == keyboard.KEY_DOWN and event.name == "enter":
        # Collect the typed string until the enter key is pressed
        roll_number = ''.join(keyboard.get_typed_strings(keyboard.record(until="enter")))
        
        if roll_number:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Extract branch code (4th to 8th character)
            branch_code = roll_number[3:8]
            branch = branch_mapping.get(branch_code, "Unknown")  # Default to "Unknown" if not found
            
            # Append the new entry
            df.loc[len(df)] = [roll_number, timestamp, branch]
            df.to_excel(excel_file, index=False)  # Save to Excel
            
            print(f"📌 Logged: {roll_number} at {timestamp}, Branch: {branch}")
