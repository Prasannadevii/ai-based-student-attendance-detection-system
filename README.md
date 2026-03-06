AI-Based Student Attendance System
Project Description

This project uses YOLO (Ultralytics) and OpenCV to automatically detect and count students from a classroom video. The system identifies people in each frame, labels them as students, and displays the total student count in real time.

Features

Detects students using YOLO object detection

Automatically counts the number of students

Displays bounding boxes and student labels

Processes classroom video input

Saves the output video with detections

Technologies Used

Python

YOLO (Ultralytics)

OpenCV

NumPy

Project Structure
student-attendance-yolo
│
├── yolo26.py
├── classroom.mp4
├── output_students.mp4
├── yolo26n.pt
└── README.md
Installation

Install the required libraries:

pip install ultralytics opencv-python numpy
How to Run

Run the Python file in VS Code or terminal:

python yolo26.py

The system will process the classroom video and display detected students along with the total count.

Output

The output video will show bounding boxes around students and display the total student count.

Demo
https://www.linkedin.com/posts/prasannadevi-s-17b088369_ai-computervision-yolo-activity-7435695665222975489-uxg5?utm_source=share&utm_medium=member_desktop&rcm=ACoAAFtQTu8BBkzCi3AM-HBP7oxDbB5QWdExsTo

Author

Prasannadevi
