<div align="center">

# 🔧 Setup Guide For Hospital Management System

### 📚 Complete Installation & Configuration Guide

[![Setup Status](https://img.shields.io/badge/Setup-Automated-brightgreen?style=for-the-badge)]()
[![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green?style=for-the-badge)]()
[![Time](https://img.shields.io/badge/Time-30%20Minutes-blue?style=for-the-badge)]()

</div>

---

## 📋 Prerequisites

> ⚠️ **Important:** Before Setting Up The Hospital Management System, Ensure You Have The Following Installed On Your System

### 🛠️ Required Software

| Software | Version | Download Link | Purpose |
|----------|---------|---------------|---------|
| 🐍 **Python** | 3.9+ | [python.org](https://python.org) | Backend Runtime |
| 🐘 **PostgreSQL** | 12+ | [postgresql.org](https://postgresql.org/download) | Database System |
| 💚 **Node.js** | 18.x | [nodejs.org](https://nodejs.org) | Email Service Runtime |
| 📦 **Git** | Latest | [git-scm.com](https://git-scm.com) | Version Control |

### 💻 System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| 🖥️ **Operating System** | Windows 10, macOS, Linux | Windows 11, macOS Latest |
| 🧠 **RAM** | 4GB | 8GB+ |
| 💾 **Storage** | 2GB Free Space | 5GB+ Free Space |
| 🌐 **Internet** | Required | High-Speed Connection |

---

## 📦 Installation Steps

### 1️⃣ Clone The Repository

```bash
# Open Command Prompt Or PowerShell
git clone <repository-url>
cd Mini-HMS
```

> 💡 **Tip:** Replace `<repository-url>` With The Actual Repository URL

---

### 2️⃣ Setup Python Virtual Environment

```bash
# Create Virtual Environment
python -m venv .venv

# Activate Virtual Environment
.\.venv\Scripts\Activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Verify Activation (Should Show (.venv) In Prompt)
python --version
pip --version
```

> ✅ **Success Indicator:** You Should See `(.venv)` In Your Command Prompt

---

### 3️⃣ Install Python Dependencies

```bash
# Install Requirements
pip install -r Requirements.txt

# Verify Installation
python -c "import django; print('Django Version:', django.get_version())"
```

> 📊 **Expected Output:** Django Version Should Be Displayed

---

### 4️⃣ Setup PostgreSQL Database

#### 🚀 Option A: Automated Setup (Recommended)

```powershell
# Run The Database Setup Script
.\Setup_Database.ps1
```

**The Script Will Automatically:**
- ✅ Detect PostgreSQL Installation
- ✅ Start PostgreSQL Service
- ✅ Create Database And User
- ✅ Grant Proper Permissions
- ✅ Test Connection

#### 🔧 Option B: Manual Setup

If The Automated Script Fails, Setup Manually:

```sql
-- Connect To PostgreSQL As Superuser
psql -U postgres

-- Create Database
CREATE DATABASE hospital_management
    WITH OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'English_United States.1252'
    LC_CTYPE = 'English_United States.1252'
    TEMPLATE = template0;

-- Create User (Optional)
CREATE USER hms_user WITH PASSWORD 'HMS@admin1608';

-- Grant Permissions
GRANT ALL PRIVILEGES ON DATABASE hospital_management TO hms_user;
GRANT ALL PRIVILEGES ON DATABASE hospital_management TO postgres;

-- Exit psql
\q
```

---

### 5️⃣ Configure Environment Variables

> 🔐 **Security:** Never Commit `.env` File To Version Control

Create A `.env` File In The Project Root Directory:

```env
# Django Settings
SECRET_KEY=your-super-secret-key-here-change-this-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration
DB_NAME=hospital_management
DB_USER=postgres
DB_PASSWORD=your-postgres-password-here
DB_HOST=localhost
DB_PORT=5432

# Email Service Configuration
SERVERLESS_EMAIL_ENDPOINT=http://localhost:3000/dev/send-email

# Google Calendar API (Optional - For Calendar Integration)
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback/
```

#### 🔑 Generating SECRET_KEY

```bash
# Generate A Secure Secret Key
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

> 📋 Copy The Generated Key To Your `.env` File

---

### 6️⃣ Run Database Migrations

```bash
# Activate Virtual Environment If Not Already
.\.venv\Scripts\Activate

# Create Migration Files
python manage.py makemigrations

# Apply Migrations
python manage.py migrate Accounts
python manage.py migrate Appointments

python manage.py migrate

# Verify Migrations
python manage.py showmigrations
```

> ✅ **Success:** All Migrations Should Show `[X]` Marks

---

### 7️⃣ Create Django Superuser

```bash
# Create Admin User
python manage.py createsuperuser

# Follow The Prompts:
# Username: admin
# Email: admin@example.com
# Password: [Choose Secure Password]
```

> 🔑 **Important:** Remember These Credentials For Admin Access

---

### 8️⃣ Setup Serverless Email Service

#### 📦 Install Node.js Dependencies

```bash
# Navigate To Email Service Directory
cd ServerlessEmailService

# Install Dependencies
npm install

# Verify Installation
npm list
```

#### ⚙️ Configure Email Service Environment

Create `.env` File In `ServerlessEmailService/` Directory:

```env
# Email Configuration
EMAIL_USER=your-gmail@gmail.com
EMAIL_PASSWORD=your-gmail-app-password

# Serverless Configuration
NODE_ENV=development
```

#### 📧 Setup Gmail App Password

1. 🔐 Go To [Google Account Settings](https://myaccount.google.com)
2. ✅ Enable 2-Factor Authentication
3. 🔑 Go To [App Passwords](https://myaccount.google.com/apppasswords)
4. ➕ Generate Password For "Hospital Management System"
5. 📋 Use The Generated Password In `.env`

#### 🚀 Start Email Service

```bash
# Start Serverless Offline
npm start
```

> 🌐 The Email Service Will Run On `http://localhost:3000`

---

### 9️⃣ Setup Google Calendar Integration (Optional)

#### ☁️ Create Google Cloud Project

1. 🌐 Go To [Google Cloud Console](https://console.cloud.google.com)
2. ➕ Create New Project: "Hospital Management System"
3. 🔌 Enable Google Calendar API
4. 🔑 Create OAuth 2.0 Credentials

#### ⚙️ Configure OAuth Consent Screen

1. 📝 Go To "OAuth consent screen"
2. 🌍 Choose "External" User Type
3. ✏️ Fill App Information:
   - **App Name:** Hospital Management System
   - **User Support Email:** Your Email
   - **Developer Contact:** Your Email
4. 🔐 Add Scopes: `https://www.googleapis.com/auth/calendar`
5. 👥 Add Test Users (Your Email)

#### 🔑 Get Client Credentials

1. 🔐 Go To "Credentials"
2. ➕ Create "OAuth 2.0 Client IDs"
3. 🌐 Choose "Web application"
4. 📝 Add Authorized Redirect URIs:
   - `http://localhost:8000/auth/google/callback/`
5. 📋 Copy Client ID And Client Secret To `.env`

---

### 🔟 Collect Static Files

```bash
# Collect Static Files For Production
python manage.py collectstatic --noinput
```

---

### 1️⃣1️⃣ Test The Installation

#### 🚀 Run Django Development Server

```bash
# Start Django Server
python manage.py runserver
```

#### 🌐 Access The Application

| Service | URL | Description |
|---------|-----|-------------|
| 🏥 **Main Application** | [http://localhost:8000](http://localhost:8000) | Homepage |
| 🔑 **Django Admin** | [http://localhost:8000/admin/](http://localhost:8000/admin/) | Admin Panel |
| 📧 **Email Service** | [http://localhost:3000/dev/send-email](http://localhost:3000/dev/send-email) | Email API |

#### ✅ Test User Registration

1. 🌐 Go To [http://localhost:8000](http://localhost:8000)
2. 📝 Click "Sign Up" For Doctor Or Patient
3. ✏️ Fill Registration Form
4. 📧 Verify Email Service Logs

<div align="center">

### 🎉 Installation Complete!

**Your Hospital Management System Is Ready To Use!**

</div>

---

## ⚙️ Configuration Files

### 🔧 Django Settings (settings.py)

Key Configuration Options:

```python
# Security
SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=True, cast=bool)
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST'),
        'PORT': config('DB_PORT'),
    }
}

# Email
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = config('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD')
```

### ☁️ Serverless Configuration (serverless.yml)

```yaml
service: hospital-email-service

provider:
  name: aws
  runtime: nodejs18.x
  stage: dev
  region: us-east-1

functions:
  SendEmail:
    handler: Handler.send_email
    events:
      - http:
          path: send-email
          method: post
          cors: true

plugins:
  - serverless-offline
  - serverless-dotenv-plugin
```

## 🔧 Troubleshooting Setup Issues

### ⚠️ Common Issues

#### ❌ PostgreSQL Connection Failed

**Symptoms:** `psycopg2.OperationalError: connection to server failed`

**Solutions:**
1. ✅ Ensure PostgreSQL Service Is Running
2. 🔑 Check Password In `.env`
3. 🌐 Verify Host And Port
4. 🧪 Test Connection: `psql -U postgres -d hospital_management`

---

#### ❌ Virtual Environment Not Activated

**Symptoms:** `ModuleNotFoundError: No module named 'django'`

**Solutions:**
1. 🔄 Activate Environment: `.\.venv\Scripts\Activate`
2. 📦 Reinstall Requirements: `pip install -r Requirements.txt`

---

#### ❌ Migrations Not Applying

**Symptoms:** `No changes detected`

**Solutions:**
1. 🗑️ Delete Migration Files: `Remove-Item Accounts\migrations\0*.py`
2. 🔄 Recreate: `python manage.py makemigrations`
3. ✅ Apply: `python manage.py migrate`

---

#### ❌ Email Service Not Starting

**Symptoms:** `npm ERR! code ENOENT`

**Solutions:**
1. 📁 Ensure In Correct Directory: `cd ServerlessEmailService`
2. 🔄 Reinstall: `Remove-Item node_modules -Recurse; npm install`

---

#### ❌ Port Already In Use

**Symptoms:** `Error: That port is already in use`

**Solutions:**
1. 🔍 Kill Process: `netstat -ano | findstr :8000`
2. 🔀 Use Different Port: `python manage.py runserver 8080`

---

### 🔐 Environment Variables Not Loading

**Symptoms:** Variables Are Undefined

**Solutions:**
1. 📄 Ensure `.env` File Exists In Correct Location
2. 📝 Check File Encoding (UTF-8)
3. ⚠️ No Spaces Around `=`
4. 🔄 Restart Services After Changes

---

### 🔑 Google OAuth Issues

**Symptoms:** `Error 400: redirect_uri_mismatch`

**Solutions:**
1. 🌐 Add Correct Redirect URI In Google Console
2. 🔒 Ensure HTTPS In Production
3. 🔑 Check Client ID And Secret

---

---

- [ ] 🐍 Python Virtual Environment Created And Activated
- [ ] 📦 All Python Dependencies Installed
- [ ] 🗄️ PostgreSQL Database Created And Accessible
- [ ] ⚙️ Environment Variables Configured
- [ ] 🔄 Database Migrations Applied
- [ ] 👤 Django Superuser Created
- [ ] 📧 Email Service Dependencies Installed
- [ ] 🔧 Email Service Environment Configured
- [ ] 📆 Google Calendar API Configured (Optional)
- [ ] 📦 Static Files Collected
- [ ] 🚀 Django Server Starts Without Errors
- [ ] 📧 Email Service Starts Without Errors
- [ ] ✅ User Registration Works
- [ ] 🔑 Login/Logout Works
- [ ] 🛡️ Admin Panel Accessible

---

## 🆘 Getting Help

If You Encounter Issues:

### 1️⃣ Check Logs

| Service | Log Location |
|---------|--------------|
| 🐍 **Django** | Console Output |
| 📧 **Email Service** | Console Output |
| 🗄️ **PostgreSQL** | Event Viewer (Windows) |

### 2️⃣ Review Documentation

| Document | Purpose |
|----------|---------|
| 📖 [README.md](README.md) | Project Overview |
| 🔧 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | Common Issues & Solutions |
| 🏗️ [ARCHITECTURE.md](ARCHITECTURE.md) | System Design |

### 3️⃣ Test Components Individually

- 🗄️ Database Connection
- 📧 Email Service
- 🐍 Django Server
- 📆 Google Integration

### 4️⃣ Search Error Messages

- 📋 Copy Exact Error
- 🔍 Search On Stack Overflow
- 📚 Check Django Documentation

---

## 🎯 Next Steps

After Successful Setup:

### 1️⃣ Explore The Application

- 📝 Register As Doctor And Patient
- 🧪 Test Appointment Booking
- 📧 Try Email Notifications
- 📆 Connect Google Calendar

### 2️⃣ Customize The Application

- 🎨 Modify Templates
- ➕ Add New Features
- 💅 Update Styling
- ⚙️ Configure Additional Settings

---

<div align="center">

## 🎉 Setup Completed Successfully!

![Success](https://img.shields.io/badge/Setup-Complete-brightgreen?style=for-the-badge)
![Ready](https://img.shields.io/badge/Status-Ready%20To%20Use-blue?style=for-the-badge)

---

### 👨‍💻 Developed By: **Anubhav Chaurasia**
### 🏷️ i8o8i-Developer

**GitHub:** [@i8o8i-Developer](https://github.com/i8o8i-Developer)

---

### 📚 For Support, Refer To [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

**Made With 💖 For The Healthcare Community**

</div>