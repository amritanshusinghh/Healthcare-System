# 🏥 Healthcare Backend – Django REST Framework

A production-ready Healthcare Backend built using **Django**, **Django REST Framework (DRF)**, **JWT Authentication**, and **PostgreSQL (Neon)**. This system allows secure management of **patients**, **doctors**, and **patient-doctor mappings**, following industry-level folder structure and best practices.

---

## 🚀 Features

### 🔐 Authentication

* User registration & login
* JWT authentication (`djangorestframework-simplejwt`)
* Secure access to all patient/doctor APIs

### 🧑‍⚕️ Patient Management

* Add, update, delete patients
* List all patients created by the logged-in user
* Fetch patient details by ID

### 👨‍⚕️ Doctor Management

* Add, update, delete doctors
* List all doctors
* Fetch doctor details by ID

### 🔗 Patient–Doctor Mapping

* Assign a doctor to a patient
* View all mappings
* View doctors assigned to a patient
* Remove mappings

### ⚙️ Technology Stack

* **Backend:** Django, DRF
* **Auth:** JWT (SimpleJWT)
* **Database:** PostgreSQL (Neon)
* **Environment Config:** `python-dotenv`
* **API Testing:** Postman

---

## 📁 Project Folder Structure

```
project_root/
│── manage.py
│── requirements.txt
│── .env
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── apps/
│   ├── authentication/
│   ├── patients/
│   ├── doctors/
│   ├── mappings/
│   └── common/
│
└── database/
    └── migrations/
```

---

## 🔧 Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/healthcare-backend.git
cd healthcare-backend
```

### 2️⃣ Create a virtual environment

```
python -m venv env
source env/bin/activate   # macOS/Linux
env\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Create `.env` file

```
SECRET_KEY=your_secret_key
DEBUG=True
DB_NAME=neondb
DB_USER=neon_user
DB_PASSWORD=your_password
DB_HOST=your_neon_hostname
DB_PORT=5432
```

### 5️⃣ Apply migrations

```
python manage.py migrate
```

### 6️⃣ Run the server

```
python manage.py runserver
```

---

## 📌 API Endpoints Summary

### 🔐 Authentication

| Method | Endpoint              | Description   |
| ------ | --------------------- | ------------- |
| POST   | `/api/auth/register/` | Register user |
| POST   | `/api/auth/login/`    | Login + JWT   |

### 🧑‍⚕️ Patients

| Method | Endpoint              | Description          |
| ------ | --------------------- | -------------------- |
| POST   | `/api/patients/`      | Add patient          |
| GET    | `/api/patients/`      | List user’s patients |
| GET    | `/api/patients/<id>/` | Get patient          |
| PUT    | `/api/patients/<id>/` | Update patient       |
| DELETE | `/api/patients/<id>/` | Delete patient       |

### 👨‍⚕️ Doctors

| Method | Endpoint             | Description   |
| ------ | -------------------- | ------------- |
| POST   | `/api/doctors/`      | Add doctor    |
| GET    | `/api/doctors/`      | List doctors  |
| GET    | `/api/doctors/<id>/` | Get doctor    |
| PUT    | `/api/doctors/<id>/` | Update doctor |
| DELETE | `/api/doctors/<id>/` | Delete doctor |

### 🔗 Patient–Doctor Mapping

| Method | Endpoint                      | Description                |
| ------ | ----------------------------- | -------------------------- |
| POST   | `/api/mappings/`              | Assign doctor to patient   |
| GET    | `/api/mappings/`              | List mappings              |
| GET    | `/api/mappings/<patient_id>/` | View doctors for a patient |
| DELETE | `/api/mappings/<id>/`         | Remove mapping             |

```
```
