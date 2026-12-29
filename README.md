# Student Management System

A simple Student Management System developed using Python, Streamlit, and MongoDB Atlas.

The application allows users to register student details, store them in a cloud database, and view registered student records through an interactive web interface.

## Features

- Register new student records.
- Store student information in MongoDB Atlas.
- View all registered students in a tabular format.
- Basic form validation.
- Cloud database connectivity.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| MongoDB Atlas | Cloud database |
| PyMongo | MongoDB connectivity |
| python-dotenv | Environment variable management |

## Project Structure

```text
student-management-system/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Database Structure

- **Database:** `sampledb`
- **Collection:** `students`

Each student document contains the following fields:

- Name
- Age
- Department
- City
- Email

## How It Works

1. Users enter student details through the Streamlit form.
2. Python validates the entered information.
3. PyMongo connects the application to MongoDB Atlas.
4. Student records are inserted into the `students` collection.
5. Registered student records are retrieved and displayed in a table.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/njali-30/student-management-system.git
cd student-management-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MongoDB Atlas

- Create a MongoDB Atlas account and cluster.
- Configure your database user and network access.
- Create a `.env` file in the project directory.

Add your MongoDB connection details:

```env
MONGO_URI=your_mongodb_connection_string
MONGO_DATABASE=sampledb
```

Replace the placeholder with your actual MongoDB Atlas connection string.

**Important:** Never upload your `.env` file or share your database credentials publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Application Preview

Screenshots of the application will be added here.

## Future Improvements

- Update existing student records.
- Delete student records.
- Search students by name or department.
- Improve input validation.