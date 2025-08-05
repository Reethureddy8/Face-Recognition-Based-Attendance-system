import pandas as pd
from glob import glob
import os
import tkinter
import csv
import tkinter as tk
from tkinter import *

def subjectchoose(text_to_speech):
    def calculate_attendance():
        Subject = tx.get()
        if Subject == "":
            t = 'Please enter the subject name.'
            text_to_speech(t)
            return

        try:
            attendance_path = os.path.join("Attendance", Subject)
            if not os.path.exists(attendance_path):
                t = f'No attendance records found for {Subject}'
                text_to_speech(t)
                return

            # Get all attendance files except the summary file
            filenames = [f for f in glob(os.path.join(attendance_path, f"{Subject}*.csv")) 
                        if not f.endswith('attendance.csv')]
            
            if not filenames:
                t = f'No attendance records found for {Subject}'
                text_to_speech(t)
                return

            print(f"Found {len(filenames)} attendance files")
            
            # Create a dictionary to store attendance for each student
            student_attendance = {}
            total_days = len(filenames)

            # Process each attendance file
            for filename in filenames:
                try:
                    df = pd.read_csv(filename)
                    # For each student in this file
                    for _, row in df.iterrows():
                        enrollment = str(row['Enrollment'])  # Convert to string to handle both '15' and '155'
                        name = row['Name']
                        key = f"{enrollment}_{name}"
                        
                        # Count this as a present day
                        if key not in student_attendance:
                            student_attendance[key] = {'Enrollment': enrollment, 'Name': name, 'Present': 0}
                        student_attendance[key]['Present'] += 1
                        
                    print(f"Processed file: {filename}")
                except Exception as e:
                    print(f"Error processing file {filename}: {e}")

            # Create final attendance dataframe
            rows = []
            for student_data in student_attendance.values():
                present_days = student_data['Present']
                percentage = int((present_days / total_days) * 100)
                rows.append({
                    'Enrollment': student_data['Enrollment'],
                    'Name': student_data['Name'],
                    'Attendance': f"{percentage}%"
                })

            # Create and save summary dataframe
            final_df = pd.DataFrame(rows)
            summary_file = os.path.join(attendance_path, 'attendance.csv')
            final_df.to_csv(summary_file, index=False)
            print(f"Saved attendance summary to {summary_file}")

            # Display results
            root = tkinter.Tk()
            root.title(f"Attendance of {Subject}")
            root.configure(background="white")
            
            # Add header showing total days
            header = tkinter.Label(
                root,
                text=f"Total Classes: {total_days}",
                fg="black",
                font=("times", 15, "bold"),
                bg="white",
                relief=tkinter.RIDGE
            )
            header.grid(row=0, column=0, columnspan=3, pady=10)
            
            # Display column headers
            columns = ['Enrollment', 'Name', 'Attendance']
            for c, col in enumerate(columns):
                label = tkinter.Label(
                    root,
                    width=10,
                    height=1,
                    fg="black",
                    font=("times", 15, "bold"),
                    bg="white",
                    text=col,
                    relief=tkinter.RIDGE,
                )
                label.grid(row=1, column=c, padx=5, pady=5)
            
            # Display attendance data
            for r, student in enumerate(rows, start=2):
                for c, col in enumerate(columns):
                    label = tkinter.Label(
                        root,
                        width=10,
                        height=1,
                        fg="black",
                        font=("times", 15, "bold"),
                        bg="white",
                        text=student[col],
                        relief=tkinter.RIDGE,
                    )
                    label.grid(row=r, column=c, padx=5, pady=5)
            
            root.mainloop()

        except Exception as e:
            print(f"Error calculating attendance: {e}")
            import traceback
            print(traceback.format_exc())
            t = 'Error calculating attendance'
            text_to_speech(t)

    subject = Tk()
    subject.title("Subject...")
    subject.geometry("580x320")
    subject.resizable(0, 0)
    subject.configure(background="white")
    titl = tk.Label(subject, bg="white", relief=RIDGE, bd=10, font=("arial", 30))
    titl.pack(fill=X)
    titl = tk.Label(
        subject,
        text="Which Subject of Attendance?",
        bg="white",
        fg="black",
        font=("arial", 25),
    )
    titl.place(x=100, y=12)

    def Attf():
        sub = tx.get()
        if sub == "":
            t="Please enter the subject name!!!"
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
        font=("times new roman", 15),
        bg="white",
        fg="black",
        height=2,
        width=10,
        relief=RIDGE,
    )
    attf.place(x=360, y=170)

    sub = tk.Label(
        subject,
        text="Enter Subject",
        width=10,
        height=2,
        bg="white",
        fg="black",
        bd=5,
        relief=RIDGE,
        font=("times new roman", 15),
    )
    sub.place(x=50, y=100)

    tx = tk.Entry(
        subject,
        width=15,
        bd=5,
        bg="white",
        fg="black",
        relief=RIDGE,
        font=("times", 30, "bold"),
    )
    tx.place(x=190, y=100)

    fill_a = tk.Button(
        subject,
        text="View Attendance",
        command=calculate_attendance,
        bd=7,
        font=("times new roman", 15),
        bg="white",
        fg="black",
        height=2,
        width=12,
        relief=RIDGE,
    )
    fill_a.place(x=195, y=170)
    subject.mainloop()
