import cv2
import pyttsx3
import winsound

# initialize voice engine
engine = pyttsx3.init()

# barcode detector
detector = cv2.barcode.BarcodeDetector()

cap = cv2.VideoCapture(0)

scanned_codes = set()  # avoid repeating same barcode

while True:
    ret, frame = cap.read()

    if not ret:
        break

    decoded_info, decoded_type, points = detector.detectAndDecode(frame)

    if decoded_info:
        for barcode in decoded_info:
            if barcode != "" and barcode not in scanned_codes:

                scanned_codes.add(barcode)

                print("Barcode:", barcode)

                # Beep sound
                winsound.Beep(1000, 200)

                # Voice message
                engine.say("Next item")
                engine.runAndWait()

    cv2.imshow("Barcode Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


