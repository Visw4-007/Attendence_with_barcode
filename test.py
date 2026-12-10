import easyocr
import cv2
from datetime import datetime
from tabulate import tabulate

# Function to scan barcode from webcam feed
def scan_barcode_from_video():
    reader = easyocr.Reader(['en'])
    
    cap = cv2.VideoCapture(0)  # Open the webcam
    if not cap.isOpened():
        print("Error: Could not access the camera.")
        return None
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Save the frame as an image
        image_path = 'temp_frame.png'
        cv2.imwrite(image_path, frame)
        
        # Read the barcode using EasyOCR
        result = reader.readtext(image_path)
        if result:
            barcode_data = result[0][1]
            cap.release()
            cv2.destroyAllWindows()
            return barcode_data
        
        # Display a message if no barcode is detected
        print("Scanning for barcode...")

        # Wait for 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    return None

# Function to display the table
def display_table(barcode_data):
    current_time = datetime.now()
    table_data = [
        ["Barcode", "Date", "Time"],
        [barcode_data, current_time.strftime("%Y-%m-%d"), current_time.strftime("%H:%M:%S")]
    ]
    
    print(tabulate(table_data, headers="firstrow", tablefmt="grid"))

# Main function to run the script
def main():
    barcode_data = scan_barcode_from_video()
    if barcode_data:
        display_table(barcode_data)
    else:
        print("No barcode detected.")

if __name__ == "__main__":
    main()
