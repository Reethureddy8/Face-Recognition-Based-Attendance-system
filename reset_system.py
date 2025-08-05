import os
import shutil

def reset_system():
    try:
        # 1. Reset StudentDetails
        print("Resetting student details...")
        if os.path.exists('StudentDetails/studentdetails.csv'):
            os.remove('StudentDetails/studentdetails.csv')
        
        # Create new empty CSV
        os.makedirs('StudentDetails', exist_ok=True)
        with open('StudentDetails/studentdetails.csv', 'w', newline='') as f:
            f.write('')
        print("✓ Student details reset")

        # 2. Reset TrainingImage directory
        print("Resetting training images...")
        if os.path.exists('TrainingImage'):
            shutil.rmtree('TrainingImage')
        os.makedirs('TrainingImage')
        print("✓ Training images reset")

        # 3. Reset TrainingImageLabel
        print("Resetting training model...")
        if os.path.exists('TrainingImageLabel'):
            shutil.rmtree('TrainingImageLabel')
        os.makedirs('TrainingImageLabel')
        print("✓ Training model reset")

        print("\nSystem reset complete! You can now register new students.")
        
    except Exception as e:
        print(f"Error during reset: {str(e)}")

if __name__ == "__main__":
    reset_system() 