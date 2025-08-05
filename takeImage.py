import csv
import os, cv2
import numpy as np
import pandas as pd
import datetime
import time



# take Image of user
def TakeImage(l1, l2, haarcasecade_path, trainimage_path, message, err_screen,text_to_speech):
    if (l1 == "") and (l2==""):
        t='Please Enter the your Enrollment Number and Name.'
        text_to_speech(t)
    elif l1=='':
        t='Please Enter the your Enrollment Number.'
        text_to_speech(t)
    elif l2 == "":
        t='Please Enter the your Name.'
        text_to_speech(t)
    else:
        try:
            # First check if enrollment number already exists
            student_details_path = os.path.abspath("StudentDetails/studentdetails.csv")
            
            # Check if the file exists and has content
            if os.path.exists(student_details_path) and os.path.getsize(student_details_path) > 0:
                df = pd.read_csv(student_details_path, header=None, names=['Enrollment', 'Name'])
                if l1 in df['Enrollment'].astype(str).values:
                    existing_name = df[df['Enrollment'].astype(str) == l1]['Name'].iloc[0]
                    error_msg = f"Error: Enrollment number {l1} is already registered to {existing_name}"
                    message.configure(text=error_msg)
                    text_to_speech(error_msg)
                    return
            
            # If enrollment doesn't exist, proceed with registration
            trainimage_path = os.path.abspath(trainimage_path)
            print(f"Training image path: {trainimage_path}")
            
            # Create the main training image directory if it doesn't exist
            if not os.path.exists(trainimage_path):
                print(f"Creating directory: {trainimage_path}")
                os.makedirs(trainimage_path)
                
            cam = cv2.VideoCapture(0)
            detector = cv2.CascadeClassifier(haarcasecade_path)
            Enrollment = l1
            Name = l2
            sampleNum = 0
            directory = f"{Enrollment}_{Name}"
            path = os.path.join(trainimage_path, directory)
            print(f"Student directory path: {path}")
            
            # Create the student's directory
            if not os.path.exists(path):
                print(f"Creating student directory: {path}")
                os.makedirs(path)
                
            # Display instructions
            print("Please follow these instructions for better face recognition:")
            print("1. Face the camera directly")
            print("2. Ensure good lighting")
            print("3. Keep a neutral expression")
            print("4. Remove glasses if possible")
            print("5. Stay still while images are being captured")
            
            while True:
                ret, img = cam.read()
                if not ret:
                    print("Failed to grab frame")
                    break
                    
                # Convert to grayscale
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                
                # Detect faces with improved parameters
                faces = detector.detectMultiScale(
                    gray,
                    scaleFactor=1.1,
                    minNeighbors=5,
                    minSize=(100, 100),
                    flags=cv2.CASCADE_SCALE_IMAGE
                )
                
                for (x, y, w, h) in faces:
                    # Draw rectangle
                    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
                    
                    # Ensure face is properly centered and sized
                    if w > 100 and h > 100:  # Only capture if face is large enough
                        sampleNum = sampleNum + 1
                        
                        # Create the image filename
                        image_filename = f"{Name}_{Enrollment}_{sampleNum}.jpg"
                        image_path = os.path.join(path, image_filename)
                        print(f"Saving image to: {image_path}")
                        
                        # Save the face image
                        face_img = gray[y:y+h, x:x+w]
                        face_img = cv2.resize(face_img, (200, 200))  # Standardize size
                        success = cv2.imwrite(image_path, face_img)
                        
                        if not success:
                            print(f"Failed to save image: {image_path}")
                            
                        # Show progress
                        cv2.putText(img, f"Images Captured: {sampleNum}/50", (10, 30),
                                  cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        
                    cv2.imshow("Frame", img)
                    
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
                elif sampleNum >= 50:  # Capture 50 good quality images
                    break
                    
            cam.release()
            cv2.destroyAllWindows()
            
            # Save student details to CSV
            row = [Enrollment, Name]
            
            # Create StudentDetails directory if it doesn't exist
            os.makedirs(os.path.dirname(student_details_path), exist_ok=True)
            
            # Write to CSV
            with open(student_details_path, 'a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(row)
                
            message.configure(text="Registration Successful!")
            text_to_speech("Registration Successful!")
            
        except Exception as e:
            print(f"Error in registration: {e}")
            message.configure(text=f"Error: {str(e)}")
            text_to_speech("Error in registration")
