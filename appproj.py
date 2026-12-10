import pandas as pd
import keyboard
from datetime import datetime
import os

# Get the current script's directory
script_directory = os.path.dirname(os.path.realpath(__file__))

# Excel file path (saving in the same directory as the script)
excel_file = os.path.join(script_directory, 'attendance.xlsx')

# Try to load existing data, else create new DataFrame
try:
    df = pd.read_excel(excel_file)
except FileNotFoundError:
    df = pd.DataFrame(columns=["Roll Number", "Timestamp"])

print("✅ Scanner is ready. Scan a barcode to log attendance!")

current_input = ""  # To store the full barcode input
previous_char = ""  # To track the previous character and avoid duplicates

while True:
    event = keyboard.read_event(suppress=True)  # Read each keystroke event
    key = event.name

    if key == "enter":  # Barcode scanners often send an "Enter" after scanning
        if current_input:  # Ensure input is not empty
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Append the new entry
            df.loc[len(df)] = [current_input, timestamp]
            df.to_excel(excel_file, index=False)  # Save to Excel

            print(f"📌 Logged: {current_input} at {timestamp}")
        else:
            print("❌ Invalid input (empty or non-alphanumeric)")

        # Reset input for next scan
        current_input = ""
        previous_char = ""
    elif len(key) == 1:  # Only capture single characters (ignore special keys like "shift" or "ctrl")
        if key != previous_char:  # Ignore duplicate characters
            current_input += key  # Append the key press to the current input
        previous_char = key  # Update the previous character
