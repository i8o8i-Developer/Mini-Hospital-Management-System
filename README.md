<div align="center">

# 🏥 Hospital Management System

### 💼 Full-Stack Web Application For Modern Healthcare Operations

[![Django](https://img.shields.io/badge/Django-4.2.7-green?style=for-the-badge&logo=django)](https://www.djangoproject.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-12%2B-blue?style=for-the-badge&logo=postgresql)](https://www.postgresql.org/)
[![Node.js](https://img.shields.io/badge/Node.js-18.x-brightgreen?style=for-the-badge&logo=node.js)](https://nodejs.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=for-the-badge&logo=bootstrap)](https://getbootstrap.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-yellow?style=for-the-badge&logo=python)](https://www.python.org/)

**A Comprehensive Solution For Doctor Availability Management, Patient Appointment Booking, And Automated Notifications With Google Calendar Integration** 📅

[🚀 Quick Start](#-quick-start) • [📖 Documentation](#-project-structure) • [🎯 Features](#-key-features) • [💻 Tech Stack](#-technology-stack) • [🤝 Contributing](#-contributing)

</div>

---

## 📋 Table Of Contents

- [🎯 Key Features](#-key-features)
- [💻 Technology Stack](#-technology-stack)
- [🚀 Quick Start](#-quick-start)
- [📝 Usage](#-usage)
- [📁 Project Structure](#-project-structure)
- [🔌 API Endpoints](#-api-endpoints)
- [🗄️ Database Schema](#️-database-schema)
- [🔐 Security Features](#-security-features)
- [🛠️ Development](#️-development)
- [🚢 Deployment](#-deployment)
- [🤝 Contributing](#-contributing)
- [🆘 Support](#-support)
- [📜 License](#-license)

## 🎯 Key Features

<table>
<tr>
<td width="50%" valign="top">

### 🔐 User Authentication System
- ✅ Separate Sign Up For Doctors And Patients
- 🔒 Secure Password Hashing (Django Built-In)
- 🎫 Session-Based Authentication
- 👥 Role-Based Access Control
- 📝 Profile Management For Both Roles

### 👨‍⚕️ Doctor Features
- 💼 Professional Profile With Specialization, Experience, Qualification
- ➕ Create, Edit, Delete Availability Slots
- 📅 View All Personal Appointments
- 📊 Dashboard With Complete Overview
- 🔒 Cannot Modify Booked Slots
- 👁️ Only See Own Appointments

### 🤒 Patient Features
- 🔍 Browse Available Doctors
- 👀 View Doctor Profiles And Available Slots
- 📆 Book Appointments
- 📜 View Booking History
- ❌ Cancel Appointments
- 📊 Dashboard With Appointment Overview
- 🔐 Only See Own Bookings

</td>
<td width="50%" valign="top">

### 📅 Appointment Management
- ⚡ Real-Time Slot Availability Checking
- 🔒 Automatic Slot Blocking On Booking
- 🚫 Prevent Double Booking
- ⏰ Future-Only Slot Validation
- ✔️ Time Slot Validation (End > Start)
- 📆 Date Validation (No Past Dates)
- 🔓 Appointment Cancellation With Slot Release

### 📧 Email Notification System
- ☁️ Serverless Architecture (Node.js + Serverless Framework)
- 👋 Welcome Email On Sign Up
- ✉️ Booking Confirmation Email
- 🎨 Professional HTML Email Templates
- 🔔 Dual Notifications (Patient + Doctor)
- 📮 SMTP Integration (Gmail/Custom)
- 🧪 Local Testing With serverless-offline

### 📆 Google Calendar Integration
- 🔐 OAuth2 Authentication Flow
- 💾 Token Storage And Management
- 🎯 Automatic Event Creation On Booking
- 🔀 Separate Events For Doctor And Patient
- 📝 Event Details With Contact Information
- ⏰ Automatic Reminders

### 🎨 User Interface
- 📱 Responsive Design (Bootstrap 5)
- 🎯 Role-Specific Dashboards
- 🧭 Intuitive Navigation
- 🏥 Professional Medical Theme
- ✅ Form Validation
- 💬 Success/Error Messages
- 📲 Mobile-Friendly Layout

</td>
</tr>
</table>

## 💻 Technology Stack

<div align="center">

### 🔧 Backend Technologies

| Technology | Description |
|------------|-------------|
| 🐍 **Django 4.2.7** | High-Level Python Web Framework |
| 🐘 **PostgreSQL 12+** | Advanced Open Source Database |
| 🗃️ **Django ORM** | Object-Relational Mapping |
| 🔐 **Session-Based Auth** | Secure Authentication System |
| 📦 **Python 3.9+** | Modern Python Runtime |

### 🎨 Frontend Technologies

| Technology | Description |
|------------|-------------|
| 📄 **Django Templates** | Server-Side Template Engine |
| 🎭 **Bootstrap 5.3** | Responsive CSS Framework |
| 🎨 **Bootstrap Icons** | Beautiful Icon Library |
| ⚡ **Vanilla JavaScript** | Pure JavaScript - No Frameworks |
| 📱 **Mobile-First Design** | Responsive Across All Devices |

### ☁️ Serverless & External Services

| Technology | Description |
|------------|-------------|
| 🚀 **Serverless Framework 3.x** | Serverless Application Framework |
| 💚 **Node.js 18.x** | JavaScript Runtime Environment |
| 📧 **Nodemailer** | Email Service Library |
| 🧪 **serverless-offline** | Local Development Plugin |
| ☁️ **AWS Lambda** | Serverless Compute Platform |
| 📮 **Gmail SMTP** | Email Delivery Service |
| 📆 **Google Calendar API v3** | Calendar Integration |
| 🔑 **Google OAuth2** | Authentication Protocol |

</div>

## 🚀 Quick Start

### ⚙️ Prerequisites

> 📋 Make Sure You Have The Following Installed:

- 🐍 **Python 3.9+** - [Download](https://python.org)
- 🐘 **PostgreSQL 12+** - [Download](https://postgresql.org/download)
- 💚 **Node.js 18.x** - [Download](https://nodejs.org)
- 📦 **Git** - [Download](https://git-scm.com)

### 📦 Installation

#### 1️⃣ Clone The Repository
```bash
git clone <repository-url>
cd Mini-HMS
```

#### 2️⃣ Setup Python Environment
```bash
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r Requirements.txt
```

#### 3️⃣ Setup Database
```powershell
.\Setup_Database.ps1
```

#### 4️⃣ Configure Environment Variables

> 🔧 Create `.env` file in project root:
   ```env
   SECRET_KEY=Your-Secret-Key-Here
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1

   # Database
   DB_NAME=hospital_management
   DB_USER=postgres
   DB_PASSWORD=Your-Postgres-Password
   DB_HOST=localhost
   DB_PORT=5432

   # Email Service
   SERVERLESS_EMAIL_ENDPOINT=http://localhost:3000/dev/send-email

   # Google Calendar
   GOOGLE_CLIENT_ID=Your-Google-Client-Id
   GOOGLE_CLIENT_SECRET=Your-Google-Client-Secret
   GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback/
   ```

#### 5️⃣ Run Migrations
```bash
python manage.py makemigrations Accounts
python manage.py makemigrations Appointments
python manage.py migrate
```

#### 6️⃣ Create Superuser
```bash
python manage.py createsuperuser
```

#### 7️⃣ Setup Email Service
```bash
cd ServerlessEmailService
npm install
# Configure .env in ServerlessEmailService folder
npm start
```

#### 8️⃣ Start Django Server
```bash
python manage.py runserver
```

<div align="center">

### 🎉 Installation Complete!

**Access Your Application At:** [http://localhost:8000](http://localhost:8000)

</div>

## 📝 Usage

<table>
<tr>
<td width="50%">

### 🤒 For Patients

1. 📝 **Sign Up** As Patient
2. 🔍 **Browse** Available Doctors
3. 👀 **View** Doctor Profiles And Slots
4. 📆 **Book** Appointments
5. 📜 **View** Booking History
6. ❌ **Cancel** Appointments If Needed

</td>
<td width="50%">

### 👨‍⚕️ For Doctors

1. 📝 **Sign Up** As Doctor
2. 💼 **Complete** Professional Profile
3. ➕ **Set** Availability Slots
4. 📅 **View** Appointments
5. 📆 **Connect** Google Calendar (Optional)

</td>
</tr>
</table>

### 🔑 Admin Features

> 🛡️ **Admin Panel Access:** [http://localhost:8000/admin/](http://localhost:8000/admin/)

- 👥 Manage Users, Appointments, Availability
- 📊 View System Statistics
- 🔧 Configure System Settings

## 📁 Project Structure

<details>
<summary>📂 Click To Expand Directory Structure</summary>

```
Mini-HMS/
├── Accounts/                    # User Authentication & Profiles
│   ├── models.py               # User, DoctorProfile, PatientProfile
│   ├── views.py                # Auth Views, Dashboards
│   ├── forms.py                # Registration & Profile Forms
│   ├── utils.py                # Email Utilities
│   ├── urls.py                 # Account URLs
│   └── admin.py                # Admin Configuration
│
├── Appointments/                # Booking Management
│   ├── models.py               # AvailabilitySlot, Appointment
│   ├── views.py                # Booking & Availability Views
│   ├── forms.py                # Appointment Forms
│   ├── utils.py                # Google Calendar Integration
│   ├── google_auth_views.py   # OAuth2 Flow
│   ├── urls.py                 # Appointment URLs
│   └── admin.py                # Admin Configuration
│
├── HospitalManagement/          # Django Project Settings
│   ├── settings.py             # Configuration
│   ├── urls.py                 # Main URL Router
│   ├── wsgi.py                 # WSGI Application
│   └── asgi.py                 # ASGI Application
│
├── ServerlessEmailService/      # Email Service
│   ├── Handler.js              # Lambda Function
│   ├── serverless.yml          # Serverless Config
│   ├── package.json            # Dependencies
│   └── README.md               # Service Documentation
│
├── Templates/                  # HTML Templates
│   ├── Base.html               # Base Template
│   ├── Accounts/               # Auth Templates
│   └── Appointments/           # Booking Templates
│
├── Static/                     # Static Files
│   ├── Css/
│   │   └── Style.css          # Custom Styles
│   └── Js/
│       └── Main.js            # Custom JavaScript
│
├── manage.py                    # Django CLI
├── Requirements.txt             # Python Dependencies
├── .env.example                 # Environment Template
├── .gitignore                   # Git Ignore Rules
├── README.md                    # Main Documentation
├── SETUP.md                     # Setup Instructions
├── QUICK_REFERENCE.md           # Quick Reference
├── TROUBLESHOOTING.md           # Problem Solving Guide
├── ARCHITECTURE.md              # System Architecture
├── PROJECT_SUMMARY.md           # This File
└── Setup_Database.ps1           # Database Setup Script
```

</details>

## 🔌 API Endpoints

### 🔐 Authentication

| Method | Endpoint | Description | 🎯 |
|--------|----------|-------------|---|
| `POST` | `/accounts/signup/doctor/` | Doctor Registration | 👨‍⚕️ |
| `POST` | `/accounts/signup/patient/` | Patient Registration | 🤒 |
| `POST` | `/accounts/login/` | User Login | 🔑 |
| `POST` | `/accounts/logout/` | User Logout | 🚪 |

### 📅 Appointments

| Method | Endpoint | Description | 🎯 |
|--------|----------|-------------|---|
| `GET` | `/appointments/doctors/` | List All Doctors | 👨‍⚕️ |
| `GET` | `/appointments/doctor/<id>/` | Doctor Details | 📋 |
| `POST` | `/appointments/book/` | Book Appointment | ✅ |
| `POST` | `/appointments/cancel/` | Cancel Appointment | ❌ |

### ⏰ Availability

| Method | Endpoint | Description | 🎯 |
|--------|----------|-------------|---|
| `GET` | `/appointments/availability/` | View Availability | 👁️ |
| `POST` | `/appointments/availability/create/` | Create Slot | ➕ |
| `POST` | `/appointments/availability/edit/` | Edit Slot | ✏️ |
| `POST` | `/appointments/availability/delete/` | Delete Slot | 🗑️ |

## 🗄️ Database Schema

<details>
<summary>📊 Click To View Database Tables</summary>

<br>

### 👥 Users Table

| Field | Type | Description |
|-------|------|-------------|
| 🔑 Id | PK | Primary Key |
| 👤 Username | Unique | User Login Name |
| 📧 Email | Unique | User Email Address |
| 🎭 Role | Enum | Doctor/Patient |
| 🔒 Password | Hashed | Encrypted Password |
| 📱 PhoneNumber | String | Contact Number |
| 🔐 GoogleAccessToken | String | OAuth Access Token |
| 🔄 GoogleRefreshToken | String | OAuth Refresh Token |
| ⏰ GoogleTokenExpiry | DateTime | Token Expiration |

### 👨‍⚕️ DoctorProfiles Table

| Field | Type | Description |
|-------|------|-------------|
| 🔑 Id | PK | Primary Key |
| 👤 User | FK → Users | User Reference |
| 🏥 Specialization | String | Medical Specialty |
| 📅 YearsOfExperience | Integer | Years In Practice |
| 🎓 Qualification | String | Medical Degrees |
| 💰 ConsultationFee | Decimal | Consultation Charge |
| 📝 Bio | Text | Doctor Biography |

### 🤒 PatientProfiles Table

| Field | Type | Description |
|-------|------|-------------|
| 🔑 Id | PK | Primary Key |
| 👤 User | FK → Users | User Reference |
| 🎂 DateOfBirth | Date | Birth Date |
| ⚧️ Gender | String | Gender Identity |
| 🏠 Address | Text | Home Address |
| 🚨 EmergencyContact | String | Emergency Number |
| 📋 MedicalHistory | Text | Medical Records |

### ⏰ AvailabilitySlots Table

| Field | Type | Description |
|-------|------|-------------|
| 🔑 Id | PK | Primary Key |
| 👨‍⚕️ Doctor | FK → Users | Doctor Reference |
| 📅 Date | Date | Slot Date |
| 🕐 StartTime | Time | Start Time |
| 🕑 EndTime | Time | End Time |
| 🔒 IsBooked | Boolean | Booking Status |
| 📝 CreatedAt | DateTime | Creation Timestamp |
| 🔄 UpdatedAt | DateTime | Last Update |

### 📆 Appointments Table

| Field | Type | Description |
|-------|------|-------------|
| 🔑 Id | PK | Primary Key |
| 🤒 Patient | FK → Users | Patient Reference |
| 👨‍⚕️ Doctor | FK → Users | Doctor Reference |
| ⏰ TimeSlot | FK → AvailabilitySlots | Slot Reference |
| 📅 Date | Date | Appointment Date |
| 📊 Status | Enum | Confirmed/Cancelled/Completed |
| 🩺 Symptoms | Text | Patient Symptoms |
| 📝 Notes | Text | Additional Notes |
| 📆 DoctorCalendarEventId | String | Google Calendar Event ID |
| 📆 PatientCalendarEventId | String | Google Calendar Event ID |
| 📝 CreatedAt | DateTime | Creation Timestamp |
| 🔄 UpdatedAt | DateTime | Last Update |

</details>

## 🔐 Security Features

<div align="center">

| Security Layer | Implementation | Status |
|----------------|----------------|--------|
| 🛡️ **CSRF Protection** | Django Middleware | ✅ Active |
| 🔒 **Password Hashing** | PBKDF2 Algorithm | ✅ Active |
| 🎫 **Session Security** | Encrypted Sessions | ✅ Active |
| 👥 **Role-Based Access** | Permission System | ✅ Active |
| ✅ **Input Validation** | Form & Model Validation | ✅ Active |
| 🚫 **SQL Injection Prevention** | ORM Parameterization | ✅ Active |
| 🛡️ **XSS Protection** | Template Auto-Escaping | ✅ Active |

</div>

## 🛠️ Development

### 🧪 Running Tests
```bash
python manage.py test
```

### 🎨 Code Formatting
```bash
# Install black and isort
pip install black isort

# Format code
black .
isort .
```

### 🔍 Linting
```bash
# Install flake8
pip install flake8

# Run linting
flake8 .
```



## 🤝 Contributing

<div align="center">

### We Love Contributions! 💖

</div>

1. 🍴 **Fork** The Repository
2. 🌿 **Create** Feature Branch
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. 💾 **Commit** Changes
   ```bash
   git commit -m 'Add AmazingFeature'
   ```
4. 📤 **Push** To Branch
   ```bash
   git push origin feature/AmazingFeature
   ```
5. 🔀 **Open** Pull Request

## 🆘 Troubleshooting

> 🔧 For Common Issues, See **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)**

## 🆘 Support

<div align="center">

### 📚 Documentation

| Document | Description |
|----------|-------------|
| 📖 [Setup Guide](SETUP.md) | Step-by-Step Installation |
| 🏗️ [Architecture Documentation](ARCHITECTURE.md) | System Design & Structure |
| 🔧 [Troubleshooting Guide](TROUBLESHOOTING.md) | Common Issues & Solutions |

</div>

## 🙏 Acknowledgments

<div align="center">

**Built With These Amazing Technologies:**

[![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Serverless](https://img.shields.io/badge/Serverless-FD5750?style=for-the-badge&logo=serverless&logoColor=white)](https://www.serverless.com/)

</div>

## 📜 License

<div align="center">

**Educational Project - Free To Use And Modify** 📖

Made With ❤️ For The Open Source Community

</div>

---

<div align="center">

## 👨‍💻 Developer

### **Anubhav Chaurasia**

**GitHub:** [@i8o8i-Developer](https://github.com/i8o8i-Developer)

---

### 🏥 Built With ❤️ For Hospital Management Efficiency

![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-1.0.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Educational-orange?style=for-the-badge)

---

### ⭐ If You Find This Project Helpful, Give It A Star!

**Made With 💖 By i8o8i-Developer**

</div>