import tkinter as tk
from tkinter import *
import os, cv2
import shutil
import csv
import numpy as np
from PIL import ImageTk, Image
import pandas as pd
import datetime
import time
import tkinter.font as font
import pyttsx3
from tkinter import filedialog
import face_recognition

# project module
import show_attendance
import takeImage
import trainImage
import automaticAttedance

# engine = pyttsx3.init()
# engine.say("Welcome!")
# engine.say("Please browse through your options..")
# engine.runAndWait()


def text_to_speech(user_text):
    engine = pyttsx3.init()
    engine.say(user_text)
    engine.runAndWait()


haarcasecade_path = "haarcascade_frontalface_default.xml"
trainimagelabel_path = (
    "./TrainingImageLabel/Trainner.yml"
)
trainimage_path = "./TrainingImage"
if not os.path.exists(trainimage_path):
    os.makedirs(trainimage_path)

studentdetail_path = (
    "./StudentDetails/studentdetails.csv"
)
attendance_path = "Attendance"

window = Tk()
window.title("Face Recognizer")
window.geometry("1500x900")
dialog_title = "QUIT"
dialog_text = "Are you sure you want to close?"
window.configure(background="white")  # Change from #1c1c1c to white


# to destroy screen
def del_sc1():
    sc1.destroy()


# error message for name and no
def err_screen():
    global sc1
    sc1 = tk.Tk()
    sc1.geometry("300x100")
    sc1.title("Warning!")
    sc1.configure(background="white")
    sc1.resizable(0, 0)
    
    tk.Label(
        sc1,
        text="Please enter all required fields!",
        fg="black",
        bg="white",
        font=("Verdana", 16, "bold"),
    ).pack(pady=20)
    
    tk.Button(
        sc1,
        text="OK",
        command=del_sc1,
        fg="black",
        bg="white",
        width=9,
        height=1,
        font=("Verdana", 15, "bold"),
    ).place(x=90, y=50)

def testVal(inStr, acttyp):
    if acttyp == "1":  # insert
        if not inStr.isdigit():
            return False
    return True


logo = Image.open("UI_Image/0001.png")
logo = logo.resize((50, 47), Image.LANCZOS)
logo1 = ImageTk.PhotoImage(logo)
titl = tk.Label(window, bg="white", relief=RIDGE, bd=10, font=("Verdana", 30))
titl.pack(fill=X)
l1 = tk.Label(window, image=logo1, bg="#fcfcfc",)
l1.place(x=100, y=10)


titl = tk.Label(
    window, text="CHAITANYA BHARATHI INSTITUTE OF TECHNOLOGY", bg="white", fg="black", font=("Verdana", 27, "bold"),
)
titl.place(x=170, y=12)

a = tk.Label(
    window,
    text="CBIT ATTENDANCE SYSTEM",
    bg="white",  # Light background
    fg="black",  # Black text
    bd=10,
    font=("Verdana", 23, "bold"),
)
a.pack()


# Register icon
ri = Image.open("UI_Image/register.png")
r = ImageTk.PhotoImage(ri)
label1 = Label(window, image=r, bg="white")
label1.image = r
label1.place(x=100, y=200)

# Attendance icon
ai = Image.open("UI_Image/attendance.png")
a = ImageTk.PhotoImage(ai)
label2 = Label(window, image=a, bg="white")
label2.image = a
label2.place(x=400, y=200)

# Upload icon
ui = Image.open("UI_Image/upload.png")
u = ImageTk.PhotoImage(ui)
label3 = Label(window, image=u, bg="white")
label3.image = u
label3.place(x=700, y=200)

# View icon
vi = Image.open("UI_Image/verifyy.png")
v = ImageTk.PhotoImage(vi)
label4 = Label(window, image=v, bg="white")
label4.image = v
label4.place(x=1000, y=200)


def TakeImageUI():
    ImageUI = Tk()
    ImageUI.title("Register New Student")
    ImageUI.geometry("780x480")
    ImageUI.configure(background="white")
    ImageUI.resizable(0, 0)
    
    # Title bar
    titl = tk.Label(ImageUI, bg="white", relief=RIDGE, bd=10, font=("Verdana", 30))
    titl.pack(fill=X)
    
    # Main title
    titl = tk.Label(
        ImageUI, 
        text="Register New Student", 
        bg="white", 
        fg="black", 
        font=("Verdana", 25, "bold"),
    )
    titl.place(x=160, y=12)

    # Enrollment Number
    lbl1 = tk.Label(
        ImageUI,
        text="Enrollment No",
        width=12,
        height=2,
        bg="white",
        fg="black",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 12, "bold"),
    )
    lbl1.place(x=100, y=100)
    
    txt1 = tk.Entry(
        ImageUI,
        width=20,
        bd=5,
        validate="key",
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("Verdana", 14, "bold"),
    )
    txt1.place(x=300, y=110)
    txt1["validatecommand"] = (txt1.register(testVal), "%P", "%d")

    # Name
    lbl2 = tk.Label(
        ImageUI,
        text="Name",
        width=12,
        height=2,
        bg="white",
        fg="black",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 12,"bold"),
    )
    lbl2.place(x=100, y=170)
    
    txt2 = tk.Entry(
        ImageUI,
        width=20,
        bd=5,
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("Verdana", 14, "bold"),
    )
    txt2.place(x=300, y=180)

    # Notification area
    lbl3 = tk.Label(
        ImageUI,
        text="Notification",
        width=12,
        height=2,
        bg="white",
        fg="black",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 12,"bold"),
    )
    lbl3.place(x=100, y=240)

    message = tk.Label(
        ImageUI,
        text="",
        width=30,
        height=2,
        bd=5,
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("Verdana", 12, "bold"),
    )
    message.place(x=300, y=250)

    def take_image():
        l1 = txt1.get()
        l2 = txt2.get()
        takeImage.TakeImage(
            l1,
            l2,
            haarcasecade_path,
            trainimage_path,
            message,
            err_screen,
            text_to_speech,
        )
        txt1.delete(0, "end")
        txt2.delete(0, "end")

    # Take Image button
    takeImg = tk.Button(
        ImageUI,
        text="Take Image",
        command=take_image,
        bd=10,
        font=("Verdana", 18, "bold"),
        bg="white",
        fg="black",
        height=2,
        width=12,
        relief=RIDGE,
    )
    takeImg.place(x=130, y=350)

    def train_image():
        trainImage.TrainImage(
            haarcasecade_path,
            trainimage_path,
            trainimagelabel_path,
            message,
            text_to_speech,
        )

    # Train Image button
    trainImg = tk.Button(
        ImageUI,
        text="Train Image",
        command=train_image,
        bd=10,
        font=("Verdana", 18, "bold"),
        bg="white",
        fg="black",
        height=2,
        width=12,
        relief=RIDGE,
    )
    trainImg.place(x=430, y=350)


def automatic_attendance():
    sub = Tk()
    sub.title("Take Attendance")
    sub.geometry("580x320")
    sub.configure(background="white")
    sub.resizable(0, 0)

    def start_attendance():
        subject = tx.get()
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
                text_to_speech(e)
                return
                
            # Initialize face detector
            facecasCade = cv2.CascadeClassifier(haarcasecade_path)
            df = pd.read_csv(studentdetail_path, header=None, names=['ID', 'Name'])
            attendance = pd.DataFrame(columns=['Enrollment', 'Name'])
            
            # Start camera
            cam = cv2.VideoCapture(0)
            now = time.time()
            future = now + 20  # Run for 20 seconds
            
            while True:
                ret, im = cam.read()
                if not ret:
                    continue
                    
                gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
                faces = facecasCade.detectMultiScale(gray, 1.3, 5)
                
                for (x, y, w, h) in faces:
                    cv2.rectangle(im, (x, y), (x + w, y + h), (255, 0, 0), 2)
                    face = gray[y:y+h, x:x+w]
                    face = cv2.resize(face, (200, 200))
                    
                    # Predict
                    Id, conf = recognizer.predict(face)
                    confidence = 100 - conf
                    
                    if confidence > 35:
                        # Check if ID exists in database
                        if Id in df['ID'].values:
                            name = df[df['ID'] == Id]['Name'].iloc[0]
                            
                            # Add to attendance if not already present
                            if Id not in attendance['Enrollment'].values:
                                attendance.loc[len(attendance)] = [Id, name]
                                print(f"Marked attendance for {name}")
                            
                            # Show name and confidence
                            cv2.putText(im, f"{name} ({confidence:.1f}%)", 
                                      (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                        else:
                            cv2.putText(im, "Unknown", (x, y-10), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                
                cv2.imshow("Taking Attendance...", im)
                
                if cv2.waitKey(1) == 27 or time.time() > future:  # ESC key or timeout
                    break
                    
            cam.release()
            cv2.destroyAllWindows()
            
            # Save attendance
            if not attendance.empty:
                ts = time.time()
                date = datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d")
                timeStamp = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
                Hour, Minute, Second = timeStamp.split(":")
                
                # Create directory if not exists
                path = os.path.join("Attendance", subject)
                if not os.path.exists(path):
                    os.makedirs(path)
                
                # Save attendance file
                fileName = os.path.join(path, f"{subject}_{date}_{Hour}-{Minute}-{Second}.csv")
                attendance.to_csv(fileName, index=False)
                
                sub.destroy()
                text_to_speech("Attendance taken successfully")
            else:
                text_to_speech("No faces were recognized")
                
        except Exception as e:
            print(f"Error: {e}")
            text_to_speech("Error taking attendance")


    #Title Bar        
    titl = tk.Label(sub, bg="white", relief=RIDGE, bd=10, font=("Verdana", 30))
    titl.pack(fill=X)
    # Title
    titl = tk.Label(
        sub,
        text="Take Attendance",
        bg="white",
        fg="black",
        font=("Verdana", 25, "bold"),
    )
    titl.place(x=125, y=12)

    

    # Subject entry
    sub_label = tk.Label(
        sub,
        text="Enter Subject",
        width=15,
        height=2,
        bg="white",
        fg="black",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 12),
    )
    sub_label.place(x=50, y=100)

    tx = tk.Entry(
        sub,
        width=20,
        bd=5,
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("Verdana", 20),
    )
    tx.place(x=220, y=100)

    # Start button
    start_button = tk.Button(
        sub,
        text="Take Attendance",
        command=start_attendance,
        bd=7,
        font=("Verdana", 12),
        bg="white",
        fg="black",
        height=2,
        width=15,
        relief=RIDGE,
    )
    start_button.place(x=195, y=170)


def view_attendance():
    show_attendance.subjectchoose(text_to_speech)

def gallery_attendance():
    # Create subject input window
    subject_window = Tk()
    subject_window.title("Enter Subject")
    subject_window.geometry("500x400")  # Increased window size
    subject_window.configure(background="white")
    subject_window.resizable(0, 0)
    subject_window.attributes('-toolwindow', 0)  # Enable normal title bar
    subject_window.lift()  # Bring window to front
    
    # Title bar with border
    title_frame = tk.Frame(subject_window, bg="white", relief=RIDGE, bd=10)
    title_frame.pack(fill=X)
    
    # Title
    titl = tk.Label(
        title_frame,
        text="Enter Subject",
        bg="white",
        fg="black",
        font=("Verdana", 20, "bold"),
    )
    titl.pack(pady=10)

    # Main content frame
    content_frame = tk.Frame(subject_window, bg="white")
    content_frame.pack(expand=True, fill=BOTH, padx=20, pady=20)
    
    # Subject entry label
    entry_label = tk.Label(
        content_frame,
        text="Subject Name:",
        bg="white",
        fg="black",
        font=("Verdana", 12),
    )
    entry_label.pack(pady=(20,5))
    
    # Subject entry
    subject_entry = tk.Entry(
        content_frame,
        width=30,  # Increased width
        bd=5,
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("Verdana", 15),
    )
    subject_entry.pack(pady=10)

    def process_images():
        subject = subject_entry.get().strip()
        if not subject:
            text_to_speech("Please enter the subject name")
            return

        subject_window.destroy()
        
        try:
            # Initialize face detector and recognizer
            detector = cv2.CascadeClassifier(haarcasecade_path)
            recognizer = cv2.face.LBPHFaceRecognizer_create()
            recognizer.read(trainimagelabel_path)
            
            # Load student details
            df = pd.read_csv(studentdetail_path, header=None, names=['Enrollment', 'Name'])
            
            # Create subject-specific attendance directory
            subject_attendance_path = os.path.join(attendance_path, subject)
            if not os.path.exists(subject_attendance_path):
                os.makedirs(subject_attendance_path)
                
            # Create attendance file with timestamp
            ts = time.time()
            date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
            timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
            Hour, Minute, Second = timeStamp.split(":")
            attendance_file = os.path.join(subject_attendance_path, f"{subject}_{date}_{Hour}-{Minute}-{Second}.csv")
            
            # Initialize attendance tracking
            attendance = {}
            
            # Select images from gallery
            image_paths = filedialog.askopenfilenames(
                title="Select Images",
                filetypes=[("Image files", "*.jpg *.jpeg *.png")]
            )
            
            if not image_paths:
                text_to_speech("No images selected")
                return
                
            # Process each selected image
            for image_path in image_paths:
                try:
                    # Read image
                    img = cv2.imread(image_path)
                    if img is None:
                        print(f"Could not read image: {image_path}")
                        continue
                        
                    # Convert to grayscale
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    
                    # Detect faces with improved parameters
                    faces = detector.detectMultiScale(
                        gray,
                        scaleFactor=1.1,
                        minNeighbors=5,
                        minSize=(100, 100)
                    )
                    
                    print(f"Found {len(faces)} faces in {image_path}")
                    
                    for (x, y, w, h) in faces:
                        # Extract face region
                        face_roi = gray[y:y+h, x:x+w]
                        
                        # Resize face to standard size
                        face_roi = cv2.resize(face_roi, (200, 200))
                        
                        # Predict the face
                        Id, confidence = recognizer.predict(face_roi)
                        
                        # Check if confidence is within threshold
                        if confidence < 50:  # Lower threshold for more lenient recognition
                            # Get student details
                            student_details = df[df['Enrollment'] == Id]
                            if not student_details.empty:
                                name = student_details['Name'].values[0]
                                enrollment = student_details['Enrollment'].values[0]
                                
                                # Mark attendance
                                attendance[enrollment] = {
                                    'name': name,
                                    'time': timeStamp,
                                    'date': date
                                }
                                
                                # Draw rectangle and text
                                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
                                cv2.putText(img, f"{name} ({enrollment})", (x, y-10), 
                                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                            else:
                                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)
                                cv2.putText(img, "Unknown", (x, y-10), 
                                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
                        else:
                            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)
                            cv2.putText(img, "Unknown", (x, y-10), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
                    
                    # Show processed image
                    cv2.imshow("Processing Image", img)
                    cv2.waitKey(2000)  # Show each image for 2 seconds
                    
                except Exception as e:
                    print(f"Error processing image {image_path}: {e}")
                    continue
                    
            cv2.destroyAllWindows()
            
            # Save attendance to CSV
            if attendance:
                # Create DataFrame from attendance dictionary
                attendance_df = pd.DataFrame([
                    {
                        'Name': details['name'],
                        'Enrollment': enrollment,
                        'Time': details['time'],
                        'Date': details['date']
                    }
                    for enrollment, details in attendance.items()
                ])
                
                # Save to CSV with headers
                attendance_df.to_csv(attendance_file, index=False)
                print(f"Attendance saved to: {attendance_file}")
                
                text_to_speech(f"Attendance marked successfully for {subject}")
            else:
                text_to_speech("No faces were recognized in the uploaded images")
                
        except Exception as e:
            print(f"Error in gallery attendance: {e}")
            text_to_speech("Error processing uploaded images")
            cv2.destroyAllWindows()

    # Process button with improved styling
    process_button = tk.Button(
        content_frame,
        text="Process Images",
        command=process_images,
        bd=5,
        font=("Verdana", 12, "bold"),
        bg="white",
        fg="black",
        height=2,
        width=15,
        relief=RIDGE,
    )
    process_button.pack(pady=30)

    # Center the window on screen
    subject_window.update_idletasks()
    width = subject_window.winfo_width()
    height = subject_window.winfo_height()
    x = (subject_window.winfo_screenwidth() // 2) - (width // 2)
    y = (subject_window.winfo_screenheight() // 2) - (height // 2)
    subject_window.geometry(f"{width}x{height}+{x}+{y}")

    subject_window.mainloop()

def delete_all_data():
    try:
        # Delete training images directory
        if os.path.exists(trainimage_path):
            shutil.rmtree(trainimage_path)
            print("Deleted training images directory")
            
        # Delete training model file
        if os.path.exists(trainimagelabel_path):
            os.remove(trainimagelabel_path)
            print("Deleted training model file")
            
        # Delete student details file
        if os.path.exists(studentdetail_path):
            os.remove(studentdetail_path)
            print("Deleted student details file")
            
        # Delete attendance directory
        if os.path.exists(attendance_path):
            shutil.rmtree(attendance_path)
            print("Deleted attendance directory")
            
        # Recreate necessary directories
        os.makedirs(trainimage_path, exist_ok=True)
        os.makedirs(attendance_path, exist_ok=True)
        print("Created fresh directories")
        
        text_to_speech("All data has been deleted successfully. You can now start fresh registration.")
        
    except Exception as e:
        print(f"Error deleting data: {e}")
        text_to_speech("Error occurred while deleting data")

# Register New Student button
r = tk.Button(
    window,
    text="Register New Student",
    command=TakeImageUI,
    bd=10,
    font=("Verdana", 14),
    bg="white",
    fg="black",
    height=2,
    width=17,
)
r.place(x=100, y=480)

# Take Attendance button
r = tk.Button(
    window,
    text="Take Attendance",
    command=automatic_attendance,
    bd=10,
    font=("Verdana", 14),  # Reduced font size
    bg="white",
    fg="black",
    height=2,
    width=17,
)
r.place(x=400, y=480)  # Adjusted x position

# Upload Image button
gallery_button = tk.Button(
    window,
    text="Upload Image",
    command=gallery_attendance,
    bd=10,
    font=("Verdana", 14),  # Reduced font size
    bg="white",
    fg="black",
    height=2,
    width=17,
)
gallery_button.place(x=700, y=480)  # Adjusted x position

# View Attendance button
r = tk.Button(
    window,
    text="View Attendance",
    command=view_attendance,
    bd=10,
    font=("Verdana", 14),  # Reduced font size
    bg="white",
    fg="black",
    height=2,
    width=17,
)
r.place(x=1000, y=480)  # Adjusted x position

# EXIT button
r = tk.Button(
    window,
    text="EXIT",
    bd=10,
    command=quit,
    font=("Verdana", 14),
    bg="white",
    fg="black",
    height=2,
    width=17,
)
r.place(x=530, y=600)

# Add Delete All Data button
delete_button = tk.Button(
    window,
    text="Delete All Data",
    command=delete_all_data,
    bd=10,
    font=("Verdana", 14),
    bg="white",
    fg="black",
    height=2,
    width=17,
)
delete_button.place(x=530, y=700)  # Position below the EXIT button

window.mainloop()
