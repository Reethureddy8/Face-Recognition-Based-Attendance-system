import os

# Ensure StudentDetails directory exists
if not os.path.exists('StudentDetails'):
    os.makedirs('StudentDetails')

# Create new empty studentdetails.csv
with open('StudentDetails/studentdetails.csv', 'w') as f:
    pass  # Creates an empty file 