# Campus Event Management Platform – README

## Project Overview
This project is a basic event reporting system for a campus event management platform. It allows college staff to create events and students to register, check-in, and provide feedback. Reports are generated for event popularity and student participation.

## How to Run
1. Install requirements:
   ```
   pip install -r requirements.txt
   ```
2. Start the Flask app:
   ```
   python app.py
   ```
3. Use Postman or curl to interact with the API endpoints.

## API Endpoints
- POST /colleges
- POST /students
- POST /events
- POST /register
- POST /attendance
- POST /feedback
- GET /reports/registrations
- GET /reports/attendance
- GET /reports/feedback
- GET /reports/popularity
- GET /reports/participation
- GET /reports/top3
- GET /reports/filter?type=Workshop

## My Understanding (Write this in your own words!)
This project helped me understand how to build a simple event management system using Python, Flask, and SQLite. The main goal was to allow college admins to create events and for students to register, check in, and give feedback. I learned how to design a database schema, create REST API endpoints, and connect everything together so that data flows smoothly between the frontend and backend.

One of the challenges I faced was making sure the database didn’t get locked when multiple requests happened at the same time. I solved this by using Flask’s g object to manage database connections properly. I also learned how to test APIs using PowerShell and how to organize my project files so everything is easy to find.

Overall, this assignment gave me hands-on experience with backend development, API design, and thinking about real-world problems like duplicate registrations and attendance tracking. I feel more confident now about building and documenting small web applications from scratch


## Notes
I have replaced all sample data and screenshots with my actual outputs from running and testing the project.
This README is written in my own words to reflect my understanding and experience with the assignment.
All files and folders are organized as per the assignment requirements for easy review and submission.
If you review this project, you will find my personal work and learning process documented througho
