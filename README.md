# Data Redundancy Removal System

A web-based system designed to identify duplicate and possible duplicate records and prevent redundant data from being stored.

## 📌 Project Overview

The Data Redundancy Removal System allows users to add records containing basic information such as name, email, phone number, and city.

The system automatically checks submitted records and classifies them as:

* **Unique Record** — added successfully to the database.
* **Exact Duplicate** — rejected because the same record already exists.
* **Possible Duplicate** — flagged when the same name and phone number already exist but other information is different.

This helps maintain cleaner and more reliable data.

## 🚀 Features

* Add new records through a web interface
* Detect exact duplicate records
* Detect possible duplicate records
* Prevent redundant data insertion
* Store verified records using SQLite
* Display unique records in a table
* Show total unique records
* Responsive web interface
* Simple and user-friendly design

## 🛠️ Technologies Used

* **Python**
* **Flask**
* **SQLite**
* **HTML5**
* **CSS3**
* **JavaScript**

## 📂 Project Structure

```text
CodeAlpha_DataRedundancyRemoval/
│
├── app.py
├── database.py
├── .gitignore
│
└── templates/
    └── index.html
```

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/sayalikalgave-pixel/CodeAlpha_DataRedundancyRemoval.git
```

### 2. Open the project folder

```bash
cd CodeAlpha_DataRedundancyRemoval
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Flask

```bash
pip install flask
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🔍 Duplicate Detection Logic

The system performs two levels of duplicate checking.

### Exact Duplicate

The system compares:

* Name
* Email
* Phone
* City

If all four values match an existing record, the record is rejected as an exact duplicate.

### Possible Duplicate

If the **name and phone number** already exist but other information differs, the system flags the record as a possible duplicate and asks the user to verify it.

## 🎯 Purpose

The project demonstrates how duplicate detection and data validation can be used to improve data quality and reduce unnecessary or redundant records in a database.

## 👩‍💻 Author

**Sayali Kalgave**

Developed as part of the **CodeAlpha Internship Project**.
