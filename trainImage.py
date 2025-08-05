import csv
import os, cv2
import numpy as np
import pandas as pd
import datetime
import time
from PIL import ImageTk, Image


# Train Image
def TrainImage(haarcasecade_path, trainimage_path, trainimagelabel_path, message,text_to_speech):
    try:
        # Initialize face detector
        detector = cv2.CascadeClassifier(haarcasecade_path)
        
        # Get faces and IDs
        faces, Ids = getImagesAndLables(trainimage_path)
        
        if not faces:
            res = "No training images found!"
            message.configure(text=res)
            text_to_speech(res)
            return
            
        # Create and train the recognizer with improved parameters
        recognizer = cv2.face.LBPHFaceRecognizer_create(
            radius=1,
            neighbors=8,
            grid_x=8,
            grid_y=8,
            threshold=100.0
        )
        
        print(f"Training on {len(faces)} images...")
        recognizer.train(faces, np.array(Ids))
        
        # Save the trained model
        recognizer.save(trainimagelabel_path)
        
        # Get training statistics
        unique_ids = len(set(Ids))
        total_images = len(faces)
        
        res = f"Training successful! Trained {total_images} images for {unique_ids} students"
        message.configure(text=res)
        text_to_speech(res)
        
        # Print detailed statistics
        print("\nTraining Statistics:")
        print(f"Total images processed: {total_images}")
        print(f"Number of unique students: {unique_ids}")
        print(f"Model saved to: {trainimagelabel_path}")
        
    except Exception as e:
        res = f"Error in training: {str(e)}"
        message.configure(text=res)
        text_to_speech(res)
        print(f"Training error: {e}")


def getImagesAndLables(path):
    imagePaths = [os.path.join(path, f) for f in os.listdir(path)]
    faces = []
    Ids = []
    
    for imagePath in imagePaths:
        if not os.path.isdir(imagePath):
            continue
            
        # Get the enrollment number from the folder name
        Id = int(os.path.split(imagePath)[-1].split("_")[0])
        
        # Get all images in the student's folder
        student_images = [os.path.join(imagePath, f) for f in os.listdir(imagePath) 
                         if f.endswith('.jpg') or f.endswith('.png')]
        
        # Process each image
        for img_path in student_images:
            try:
                # Read image
                pilImage = Image.open(img_path).convert('L')
                imageNp = np.array(pilImage, 'uint8')
                
                # Detect faces in the image
                faces.append(imageNp)
                Ids.append(Id)
                
                # Print progress
                print(f"Processed image: {img_path}")
                
            except Exception as e:
                print(f"Error processing image {img_path}: {e}")
                continue
    
    return faces, Ids
