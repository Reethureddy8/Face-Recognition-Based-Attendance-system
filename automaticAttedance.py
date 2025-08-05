import tkinter as tk
from tkinter import *
import os, cv2
import sys
import shutil
import csv
import numpy as np
from PIL import ImageTk, Image
import pandas as pd
import datetime
import time
import tkinter.ttk as tkk
import tkinter.font as font
from tkinter import filedialog
import face_recognition  # We'll need to install this: pip install face_recognition

haarcasecade_path = "haarcascade_frontalface_default.xml"
trainimagelabel_path = (
    "TrainingImageLabel\\Trainner.yml"
)
trainimage_path = "TrainingImage"
studentdetail_path = (
    "StudentDetails\\studentdetails.csv"
)
attendance_path = "Attendance"

print(f"Python version: {sys.version}")
print(f"OpenCV version: {cv2.__version__}")
print(f"OpenCV path: {cv2.__file__}")

def save_face_image(gray_face, enrollment, name, trainimage_path):
    """Save a detected face image to the training folder"""
    try:
        # Create student directory if it doesn't exist
        student_dir = os.path.join(trainimage_path, f"{enrollment}_{name}")
        if not os.path.exists(student_dir):
            os.makedirs(student_dir)
            
        # Count existing images
        existing_images = [f for f in os.listdir(student_dir) if f.endswith('.jpg')]
        next_num = len(existing_images) + 1
        
        # Save the new image
        image_path = os.path.join(student_dir, f"{name}_{enrollment}_{next_num}.jpg")
        success = cv2.imwrite(image_path, gray_face)
        if success:
            print(f"Saved new training image: {image_path}")
        return success
    except Exception as e:
        print(f"Error saving face image: {str(e)}")
        return False

def save_attendance(attendance, subject):
    """Save the attendance data to a CSV file"""
    try:
        # Create timestamp
        ts = time.time()
        date = datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d")
        timeStamp = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
        Hour, Minute, Second = timeStamp.split(":")
        
        # Create directory if it doesn't exist
        path = os.path.join(attendance_path, subject)
        if not os.path.exists(path):
            os.makedirs(path)
            
        # Create filename with timestamp
        fileName = os.path.join(
            path,
            f"{subject}_{date}_{Hour}-{Minute}-{Second}.csv"
        )
        
        # Save attendance
        attendance = attendance.drop_duplicates(["Enrollment"], keep="first")
        attendance.to_csv(fileName, index=False)
        print(f"Attendance saved to {fileName}")
        return True
    except Exception as e:
        print(f"Error saving attendance: {e}")
        return False

# for choose subject and fill attendance
def subjectChoose(text_to_speech):
    def FillAttendance():
        sub = tx.get()
        now = time.time()
        future = now + 20
        
        try:
            # Load recognizer and face detector
            recognizer = cv2.face.LBPHFaceRecognizer_create()
            recognizer.read(trainimagelabel_path)
            facecasCade = cv2.CascadeClassifier(haarcasecade_path)
            
            # Load student details
            print("\n=== Loading Student Details ===")
            df = pd.read_csv(studentdetail_path, header=None, names=['ID', 'Name'])
            print("Currently registered students:")
            print(df)
            
            # Verify only authorized IDs are present
            valid_ids = df['ID'].unique()
            print(f"Valid IDs in system: {valid_ids}")

            cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            attendance = pd.DataFrame(columns=['Enrollment', 'Name'])
            
            while True:
                ret, im = cam.read()
                if not ret or im is None:
                    continue

                display_im = im.copy()
                gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
                
                # More strict face detection parameters
                faces = facecasCade.detectMultiScale(
                    gray,
                    scaleFactor=1.1,
                    minNeighbors=5,  # Increased from 3 to 5 for fewer false positives
                    minSize=(50, 50),  # Increased minimum face size
                    flags=cv2.CASCADE_SCALE_IMAGE
                )

                for (x, y, w, h) in faces:
                    try:
                        # Draw blue rectangle for detected face
                        cv2.rectangle(display_im, (x, y), (x + w, y + h), (255, 0, 0), 2)
                        
                        # Prepare face image
                        face_roi = gray[y:y+h, x:x+w]
                        face_roi = cv2.resize(face_roi, (200, 200))
                        
                        # Get prediction
                        Id, conf = recognizer.predict(face_roi)
                        confidence_score = 100 - conf
                        
                        # Only process IDs that are in our current student details
                        if Id in valid_ids:
                            if confidence_score > 35:  # Increased threshold
                                matching_students = df[df['ID'] == Id]
                                if not matching_students.empty:
                                    name = matching_students.iloc[0]['Name']
                                    
                                    # Add to attendance if not already present
                                    if Id not in attendance['Enrollment'].values:
                                        attendance.loc[len(attendance)] = [Id, name]
                                        print(f"Marked attendance for {name} (ID: {Id})")
                                    
                                    # Draw green rectangle and name
                                    cv2.rectangle(display_im, (x, y), (x + w, y + h), (0, 255, 0), 2)
                                    cv2.putText(display_im, f"{name}", 
                                              (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                        else:
                            print(f"Detected ID {Id} not in current student list")
                            cv2.putText(display_im, "Invalid ID", 
                                      (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

                        # Always show confidence
                        cv2.putText(display_im, f"Conf: {confidence_score:.1f}%", 
                                  (x, y+h+20), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
                    
                    except Exception as e:
                        print(f"Error processing face: {e}")

                cv2.imshow("Filling Attendance...", display_im)
                
                key = cv2.waitKey(1) & 0xFF
                if key == 27 or time.time() > future:
                    break

            cam.release()
            cv2.destroyAllWindows()

            if not attendance.empty:
                if save_attendance(attendance, sub):
                    m = f"Attendance Filled Successfully for {sub}"
                else:
                    m = "Error saving attendance"
            else:
                m = "No faces were recognized for attendance"
            
            Notifica.configure(
                text=m,
                bg="white",
                fg="black",
                width=33,
                relief=RIDGE,
                bd=5,
                font=("Verdana", 15, "bold"),
            )
            text_to_speech(m)
            Notifica.place(x=20, y=250)

        except Exception as e:
            print(f"Error: {e}")

    ###windo is frame for subject chooser
    subject = Tk()
    subject.title("Subject Selection")
    subject.geometry("580x320")
    subject.resizable(0, 0)
    subject.configure(background="white")

    titl = tk.Label(
        subject, 
        bg="white",
        relief=RIDGE, 
        bd=10, 
        font=("Verdana", 30, "bold")
    )
    titl.pack(fill=X)

    titl = tk.Label(
        subject,
        text="Enter Subject Name",
        bg="white",
        fg="black",
        font=("Verdana", 25, "bold"),
    )
    titl.place(x=160, y=12)

    Notifica = tk.Label(
        subject,
        text="Attendance Status",
        bg="white",
        fg="black",
        width=33,
        height=2,
        font=("Verdana", 15, "bold"),
    )

    sub = tk.Label(
        subject,
        text="Enter Subject",
        width=10,
        height=2,
        bg="white",
        fg="black",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 15),
    )
    sub.place(x=50, y=100)

    tx = tk.Entry(
        subject,
        width=15,
        bd=5,
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("Verdana", 30, "bold"),
    )
    tx.place(x=190, y=100)

    fill_a = tk.Button(
        subject,
        text="Fill Attendance",
        command=FillAttendance,
        bd=7,
        font=("Verdana", 15),
        bg="white",
        fg="black",
        height=2,
        width=12,
        relief=RIDGE,
    )
    fill_a.place(x=195, y=170)

    def Attf():
        sub = tx.get()
        if sub == "":
            t = "Please enter the subject name!!!"
            text_to_speech(t)
        else:
            os.startfile(
                f"Attendance\\{sub}"
            )

    attf = tk.Button(
        subject,
        text="Check Sheets",
        command=Attf,
        bd=7,
        font=("Verdana", 15),
        bg="white",
        fg="black",
        height=2,
        width=10,
        relief=RIDGE,
    )
    attf.place(x=360, y=170)

    subject.mainloop()

def confirm_face_window(image, name, confidence):
    """Show a window to confirm if the detected face is correct"""
    result = {"confirmed": False}
    
    confirm_window = tk.Tk()
    confirm_window.title("Confirm Face Detection")
    confirm_window.geometry("400x500")
    confirm_window.configure(background="white")
    
    # Convert OpenCV image to PhotoImage
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = Image.fromarray(image)
    image = ImageTk.PhotoImage(image)
    
    # Show the face image
    image_label = tk.Label(confirm_window, image=image, bg="white")
    image_label.image = image
    image_label.pack(pady=10)
    
    # Show the detected name and confidence
    info_text = f"Detected: {name}\nConfidence: {confidence:.1f}%"
    info_label = tk.Label(
        confirm_window,
        text=info_text,
        fg="black",
        bg="white",
        font=("Verdana", 15, "bold")
    )
    info_label.pack(pady=10)
    
    def confirm():
        result["confirmed"] = True
        confirm_window.destroy()
        
    def reject():
        result["confirmed"] = False
        confirm_window.destroy()
    
    # Confirm/Reject buttons
    tk.Button(
        confirm_window,
        text="✓ Confirm",
        command=lambda: confirm(),
        bg="white",
        fg="black",
        font=("Verdana", 15, "bold"),
        width=10
    ).pack(pady=5)
    
    tk.Button(
        confirm_window,
        text="✗ Reject",
        command=lambda: reject(),
        bg="white",
        fg="black",
        font=("Verdana", 15, "bold"),
        width=10
    ).pack(pady=5)
    
    confirm_window.wait_window()
    return result["confirmed"]

def align_face(image, face_cascade):
    """Align face for better recognition"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)
    
    if len(faces) > 0:
        (x, y, w, h) = faces[0]
        face = image[y:y+h, x:x+w]
        return cv2.resize(face, (200, 200))
    return None

def process_gallery_image(image_path, known_face_encodings, known_face_names, attendance):
    """Process image using face_recognition library for better accuracy"""
    try:
        # Load image
        image = face_recognition.load_image_file(image_path)
        
        # Find all faces in the image
        face_locations = face_recognition.face_locations(image, model="cnn")
        face_encodings = face_recognition.face_encodings(image, face_locations)
        
        # Convert image for display
        display_im = cv2.imread(image_path)
        
        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            # Compare with known faces
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.5)
            name = "Unknown"
            confidence = 0
            
            if True in matches:
                # Find best match
                face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
                best_match_index = np.argmin(face_distances)
                confidence = (1 - face_distances[best_match_index]) * 100
                
                if confidence > 50:  # 50% confidence threshold
                    name = known_face_names[best_match_index]
                    
                    # Show confirmation dialog
                    face_image = display_im[top:bottom, left:right]
                    if confirm_face_window(face_image, name, confidence):
                        # Mark attendance
                        if name not in attendance['Name'].values:
                            enrollment = name.split('_')[0]  # Assuming format: "ID_Name"
                            attendance.loc[len(attendance)] = [enrollment, name.split('_')[1]]
                            
                        # Draw green box for confirmed face
                        cv2.rectangle(display_im, (left, top), (right, bottom), (0, 255, 0), 2)
                        cv2.putText(display_im, f"{name}", (left, top - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)
                        cv2.putText(display_im, f"Conf: {confidence:.1f}%", (left, bottom + 20),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)
                    else:
                        # Draw red box for rejected face
                        cv2.rectangle(display_im, (left, top), (right, bottom), (0, 0, 255), 2)
                        cv2.putText(display_im, "Rejected", (left, top - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)
                else:
                    # Draw red box for low confidence
                    cv2.rectangle(display_im, (left, top), (right, bottom), (0, 0, 255), 2)
                    cv2.putText(display_im, f"Low Conf: {confidence:.1f}%", (left, top - 10),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)
            else:
                # Draw red box for unknown face
                cv2.rectangle(display_im, (left, top), (right, bottom), (0, 0, 255), 2)
                cv2.putText(display_im, "Unknown", (left, top - 10),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)
                
        return display_im
        
    except Exception as e:
        print(f"Error processing image: {e}")
        return None

def register_new_student(id, name):
    """Modified registration process using face_recognition"""
    try:
        cam = cv2.VideoCapture(0)
        student_dir = os.path.join("TrainingImage", f"{id}_{name}")
        os.makedirs(student_dir, exist_ok=True)
        
        count = 0
        while count < 30:  # Take 30 training images
            ret, frame = cam.read()
            if not ret:
                continue
                
            # Detect face
            face_locations = face_recognition.face_locations(frame)
            if face_locations:
                top, right, bottom, left = face_locations[0]
                face_image = frame[top:bottom, left:right]
                
                # Save face image
                cv2.imwrite(os.path.join(student_dir, f"{name}_{count}.jpg"), face_image)
                count += 1
                
                # Draw rectangle
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, f"Images Captured: {count}/30", (10, 30),
                          cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
            cv2.imshow("Registration", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
        cam.release()
        cv2.destroyAllWindows()
        
        # Save to student details
        with open('StudentDetails/studentdetails.csv', 'a') as f:
            f.write(f"{id},{name}\n")
            
        return True
        
    except Exception as e:
        print(f"Error in registration: {e}")
        return False

def select_gallery_images():
    """Open file dialog to select multiple images"""
    file_paths = filedialog.askopenfilenames(
        title="Select Images",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif"),
            ("All files", "*.*")
        ]
    )
    return file_paths

def FillAttendanceFromGallery():
    def process_gallery_attendance():
        subject = subject_entry.get()
        if subject == "":
            t = "Please enter the subject name!!!"
            text_to_speech(t)
            return
            
        try:
            # Initialize face recognition
            recognizer = cv2.face.LBPHFaceRecognizer_create()
            try:
                recognizer.read(trainimagelabel_path)
            except:
                e = "Model not found, please train model"
                Notifica.configure(text=e, bg="white", fg="black", width=33, font=("times", 15, "bold"))
                Notifica.place(x=20, y=250)
                text_to_speech(e)
                return
                
            # Initialize face detector
            facecasCade = cv2.CascadeClassifier(haarcasecade_path)
            df = pd.read_csv(studentdetail_path, header=None, names=['ID', 'Name'])
            attendance = pd.DataFrame(columns=['Enrollment', 'Name'])
            
            # Select images from gallery
            image_paths = select_gallery_images()
            if not image_paths:
                return
                
            # Process each selected image
            for image_path in image_paths:
                display_im, faces_found = process_gallery_image(
                    image_path, recognizer, facecasCade, df, attendance
                )
                
                if display_im is not None:
                    # Show processed image
                    cv2.imshow("Processing Gallery Image", display_im)
                    cv2.waitKey(2000)  # Show each image for 2 seconds
            
            cv2.destroyAllWindows()
            
            # Save attendance
            if not attendance.empty:
                ts = time.time()
                date = datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d")
                timeStamp = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
                Hour, Minute, Second = timeStamp.split(":")
                
                path = os.path.join(attendance_path, subject)
                if not os.path.exists(path):
                    os.makedirs(path)
                    
                fileName = os.path.join(
                    path,
                    f"{subject}_{date}_{Hour}-{Minute}-{Second}.csv"
                )
                attendance.to_csv(fileName, index=False)
                
                m = f"Attendance Filled Successfully from Gallery Images for {subject}"
                gallery_window.destroy()  # Close the subject input window
                
            else:
                m = "No faces were recognized in the gallery images"
            text_to_speech(m)
                
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            print(traceback.format_exc())

    # Create subject input window
    gallery_window = tk.Tk()
    gallery_window.title("Gallery Attendance")
    gallery_window.geometry("580x320")
    gallery_window.configure(background="black")

    # Subject input label
    subject_label = tk.Label(
        gallery_window,
        text="Enter Subject",
        width=10,
        height=2,
        bg="white",
        fg="black",
        bd=5,
        relief=RIDGE,
        font=("times new roman", 15),
    )
    subject_label.place(x=50, y=100)

    # Subject input field
    subject_entry = tk.Entry(
        gallery_window,
        width=15,
        bd=5,
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("times", 30, "bold"),
    )
    subject_entry.place(x=190, y=100)

    # Process button
    process_button = tk.Button(
        gallery_window,
        text="Process Gallery Images",
        command=process_gallery_attendance,
        bd=7,
        font=("times new roman", 15),
        bg="white",
        fg="black",
        height=2,
        width=20,
        relief=RIDGE,
    )
    process_button.place(x=195, y=170)

    gallery_window.mainloop()
