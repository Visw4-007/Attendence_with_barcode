import cv2
import easyocr
from datetime import datetime
from tabulate import tabulate

# Function to scan barcode from webcam feed using EasyOCR
def scan_barcode_from_video():
    reader = easyocr.Reader(['en'])  # Initialize EasyOCR reader

    cap = cv2.VideoCapture(0)  # Open the webcam
    if not cap.isOpened():
        print("Error: Could not access the camera.")
        return None
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Convert the frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Apply Gaussian blur to reduce noise
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        # Use adaptive thresholding to enhance the barcode area contrast
        thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                       cv2.THRESH_BINARY, 11, 2)

        # Find contours in the thresholded image
        contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        barcode_data = None
        
        # Iterate over each contour found
        for contour in contours:
            # Approximate the contour to get a polygon
            epsilon = 0.02 * cv2.arcLength(contour, True)
            approx = cv2.approxPolyDP(contour, epsilon, True)

            # Check if the contour is rectangular (potential barcode area)
            if len(approx) == 4:
                x, y, w, h = cv2.boundingRect(approx)

                # Crop the detected region to focus on the potential barcode area
                roi = frame[y:y+h, x:x+w]

                # Use EasyOCR to read text in the cropped region (potential barcode area)
                result = reader.readtext(roi)

                # If EasyOCR detects any text (barcode), extract it
                if result:
                    barcode_data = result[0][1]
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)  # Draw a green box around the barcode
                    break  # Exit after detecting the barcode
        
        # Display the frame with barcode detection
        if barcode_data:
            cv2.putText(frame, f"Barcode Detected: {barcode_data}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
        else:
            cv2.putText(frame, "Scanning for barcode...", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
        
        # Show the image with barcode detection or scanning message
        cv2.imshow("Barcode Scanner", frame)

        # Wait for 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

    return barcode_data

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
