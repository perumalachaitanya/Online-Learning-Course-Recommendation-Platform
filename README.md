# 📚 Online Learning & Course Recommendation Platform

## Project Overview

The Online Learning & Course Recommendation Platform is a Streamlit-based learning management system that allows users to register, browse courses, enroll in courses, track learning progress, and receive personalized course recommendations based on skills and interests.

This project simulates a real-world EdTech platform and demonstrates full-stack development concepts including authentication, database management, recommendation systems, and dashboard analytics.

---

## Problem Statement

Modern learners often struggle to find relevant courses among thousands of available options.

This platform solves that problem by:

* Allowing learners to define skills and interests
* Tracking learning progress
* Recommending relevant courses
* Providing a personalized learning experience

---

## Features

### User Management

* User Registration
* User Login
* Session Management
* Logout Functionality

### Course Management

* Browse Courses
* Search Courses
* Course Details
* Course Categories

### Learning Features

* Course Enrollment
* Progress Tracking
* Completion Tracking
* Certificates

### Recommendation System

* Skill-Based Recommendations
* Interest-Based Recommendations
* Recommendation Scoring
* Personalized Learning Suggestions
* Excludes Already Enrolled Courses

### Analytics

* Dashboard Statistics
* Progress Analytics
* Platform Statistics

---

## Recommendation Logic

The recommendation engine uses:

### Skill Matching

Example:

User Skills:

* Python
* AI
* Machine Learning

Course Skills:

* Python
* AI
* Deep Learning

Matching skills increase recommendation score.

### Interest Matching

Example:

User Interest:

* Artificial Intelligence

Course Category:

* Artificial Intelligence

Category match increases recommendation score.

---

## Tech Stack

| Technology   | Purpose                 |
| ------------ | ----------------------- |
| Python       | Backend Logic           |
| Streamlit    | Frontend UI             |
| SQLite       | Database                |
| Pandas       | Data Processing         |
| Scikit-Learn | Recommendation Concepts |
| VS Code      | Development             |
| GitHub       | Version Control         |

---

## Project Structure

Online-Learning-Course-Recommendation-Platform/

├── app.py

├── assets/

├── database/

│ ├── db.py

│ └── database.db

├── pages/

│ ├── register.py

│ ├── login.py

│ ├── dashboard.py

│ ├── courses.py

│ ├── enrolled_courses.py

│ ├── progress.py

│ ├── recommendations.py

│ ├── certificates.py

│ └── platform_statistics.py

├── recommendation/

│ └── recommender.py

├── data/

│ └── course_images.py

├── screenshots/

├── requirements.txt

└── README.md

---

## Database Design

### Users Table

* id
* name
* email
* password
* skills
* interests

### Courses Table

* id
* title
* category
* skills
* description

### Enrollments Table

* id
* user_id
* course_id
* progress

---

## How To Run

### Clone Repository

```bash
git clone <repository-url>
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Initialize Database

```bash
python init_db.py
```

### Run Application

```bash
streamlit run app.py
```

---

## Screenshots

### Home Page

![Home](screenshots/home_page.png)

### Register Page

![Register](screenshots/register_page.png)

### Login Page

![Login](screenshots/login_page.png)

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Course Listing

![Courses](screenshots/course_listing.png)

### Enrollment

![Enrollment](screenshots/course_enrollment.png)

### Enrolled Courses

![Enrolled Courses](screenshots/enrolled_courses.png)

### Progress Tracking

![Progress](screenshots/progress_tracking.png)

### Recommendations

![Recommendations](screenshots/recommendations.png)

### Certificates

![Certificates](screenshots/certificates.png)

### Platform Statistics

![Statistics](screenshots/platform_statistics.png)

---

## Learning Outcomes

Through this project I learned:

* Streamlit Application Development
* SQLite Database Integration
* Authentication Systems
* Session Management
* Recommendation System Design
* Dashboard Development
* CRUD Operations
* GitHub Project Documentation

---

## Future Enhancements

* Video Lessons
* Quiz Module
* Instructor Dashboard
* Admin Panel
* Email Notifications
* Machine Learning Recommendation Model
* Cloud Deployment

---

## Author

Perumala Chaitanya

Full Stack Development | Python Development | AI Enthusiast
