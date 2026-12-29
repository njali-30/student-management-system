# Student Management System

A simple Student Management System built using Python, Streamlit, and MongoDB Atlas.

The application allows users to register student details and view the registered student records through a web interface.

## Features

- Add new student records.
- Store student information in MongoDB Atlas.
- View all registered students.
- Display student records in a table.
- Basic form validation.

## Technologies Used

- **Python** – Application development
- **Streamlit** – User interface
- **MongoDB Atlas** – Cloud database
- **PyMongo** – Python library for MongoDB connectivity
- **python-dotenv** – Environment variable management

## Project Structure

```text
student-management/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Database Structure

**Database:** `sampledb`

**Collection:** `students`

Each student record contains:

- Name
- Age
- Department
- City
- Email

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd student-management
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MongoDB Atlas

Create a `.env` file in the project directory.

Add your MongoDB connection details:

```env
MONGO_URI=your_mongodb_connection_string
MONGO_DATABASE=sampledb
```

Replace the placeholder with your own MongoDB Atlas connection string. Never share or upload your `.env` file.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Application

The application provides a simple interface to register students and view their records stored in MongoDB Atlas.