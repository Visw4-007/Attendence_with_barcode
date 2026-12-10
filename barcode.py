import datetime
from pyzbar.pyzbar import decode
from PIL import Image
import time
from tabulate import tabulate

# Function to scan and decode the barcode from an image
def scan_barcode(image_path):
    image = Image.open(image_path)
    barcodes = decode(image)
    
    if barcodes:
        # Extract the barcode data
        barcode_data = barcodes[0].data.decode('utf-8')
        return barcode_data
    else:
        return None

# Function to display the table
def display_table(barcode_data):
    current_time = datetime.datetime.now()
    table_data = [
        ["Barcode", "Date", "Time"],
        [barcode_data, current_time.strftime("%Y-%m-%d"), current_time.strftime("%H:%M:%S")]
    ]
    
    print(tabulate(table_data, headers="firstrow", tablefmt="grid"))

# Main function to simulate barcode scanning
def main():
    while True:
        # Simulate waiting for barcode input from scanner
        print("Place the barcode in front of the scanner...")
        time.sleep(3)  # Simulating delay between barcode scans
        
        # Simulate barcode scanning by specifying image path for barcode
        # You can replace 'barcode_image.png' with the actual path to the image that was scanned
        barcode_data = scan_barcode('barcode_image.png')  # Use a valid image path
        if barcode_data:
            display_table(barcode_data)
        else:
            print("No barcode detected, please try again.")

if __name__ == "__main__":
    main()
