# System Architecture

## High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                            │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │
│  │   Browser    │  │    Mobile    │  │   Tablet     │           │
│  │  (Desktop)   │  │   Browser    │  │   Browser    │           │
│  └──────────────┘  └──────────────┘  └──────────────┘           │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTPS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                         │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐     │
│  │              Django Templates (HTML)                   │     │
│  │  - Base Template                                       │     │
│  │  - Account Templates (Login, Signup, Dashboards)       │     │
│  │  - Appointment Templates (Booking, Availability)       │     │
│  └────────────────────────────────────────────────────────┘     │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐     │
│  │         Static Assets (CSS, JavaScript)                │     │
│  │  - Bootstrap 5.3                                       │     │
│  │  - Custom CSS (Style.css)                              │     │
│  │  - Custom JS (Main.js)                                 │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      APPLICATION LAYER                          │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐     │
│  │                Django Web Framework                    │     │
│  │                                                        │     │
│  │  ┌──────────────────┐     ┌─────────────────────┐      │     │
│  │  │  Accounts App    │     │  Appointments App   │      │     │
│  │  │                  │     │                     │      │     │
│  │  │  - Models        │     │  - Models           │      │     │
│  │  │  - Views         │     │  - Views            │      │     │
│  │  │  - Forms         │     │  - Forms            │      │     │
│  │  │  - Utils         │     │  - Utils            │      │     │
│  │  │  - Auth Logic    │     │  - Booking Logic    │      │     │
│  │  └──────────────────┘     └─────────────────────┘      │     │
│  │                                                        │     │
│  │  ┌────────────────────────────────────────────────┐    │     │
│  │  │          Middleware                            │    │     │
│  │  │  - Authentication                              │    │     │
│  │  │  - CSRF Protection                             │    │     │
│  │  │  - Session Management                          │    │     │
│  │  └────────────────────────────────────────────────┘    │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┼─────────┐
                    │         │         │
                    ▼         ▼         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      INTEGRATION LAYER                          │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │
│  │   Database   │  │    Email     │  │   Google     │           │
│  │  PostgreSQL  │  │   Service    │  │   Calendar   │           │
│  │              │  │ (Serverless) │  │     API      │           │
│  └──────────────┘  └──────────────┘  └──────────────┘           │
└─────────────────────────────────────────────────────────────────┘
```

## Component Architecture

### 1. User Management Flow

```
┌─────────┐
│  User   │
└────┬────┘
     │
     ▼
┌─────────────────┐
│ Sign Up / Login │
└────┬────────────┘
     │
     ├─ Doctor ──► ┌──────────────────┐
     │             │ DoctorProfile    │
     │             │ - Specialization │
     │             │ - Experience     │
     │             └──────────────────┘
     │
     └─ Patient ─► ┌──────────────────┐
                   │ PatientProfile   │
                   │ - Medical History│
                   │ - Emergency Info │
                   └──────────────────┘
```

### 2. Appointment Booking Flow

```
┌────────────┐
│   Patient  │
└─────┬──────┘
      │
      ▼
┌──────────────────┐
│ Browse Doctors   │
└─────┬────────────┘
      │
      ▼
┌──────────────────┐
│ View Available   │
│    Slots         │
└─────┬────────────┘
      │
      ▼
┌──────────────────┐
│ Select Slot      │
└─────┬────────────┘
      │
      ▼
┌──────────────────────────────┐
│ Book Appointment             │
│ ┌──────────────────────────┐ │
│ │ 1. Validate Availability │ │
│ │ 2. Create Appointment    │ │
│ │ 3. Block Slot            │ │
│ │ 4. Send Emails           │ │
│ │ 5. Create Calendar Event │ │
│ └──────────────────────────┘ │
└──────────────────────────────┘
```

### 3. Doctor Availability Flow

```
┌────────────┐
│   Doctor   │
└─────┬──────┘
      │
      ▼
┌──────────────────┐
│ Create           │
│ Availability     │
└─────┬────────────┘
      │
      ▼
┌──────────────────────────────┐
│ AvailabilitySlot             │
│ ┌──────────────────────────┐ │
│ │ - Date Validation        │ │
│ │ - Time Validation        │ │
│ │ - Overlap Check          │ │
│ │ - Save To Database       │ │
│ └──────────────────────────┘ │
└──────────────────────────────┘
      │
      ▼
┌──────────────────┐
│ Visible To       │
│ Patients         │
└──────────────────┘
```

### 4. Email Notification Flow

```
┌─────────────────┐
│ Trigger Event   │
│ (Signup/Book)   │
└────┬────────────┘
     │
     ▼
┌─────────────────────────┐
│ Django Backend          │
│ - Prepare Email Data    │
│ - Call Serverless API   │
└────┬────────────────────┘
     │ HTTP POST
     ▼
┌─────────────────────────────────┐
│ Serverless Email Service        │
│ ┌─────────────────────────────┐ │
│ │ Lambda Function (Node.js)   │ │
│ │ - Parse Request             │ │
│ │ - Generate HTML Template    │ │
│ │ - Connect To SMTP           │ │
│ │ - Send Email                │ │
│ └─────────────────────────────┘ │
└────┬────────────────────────────┘
     │
     ▼
┌─────────────────┐
│ Email Provider  │
│ (Gmail SMTP)    │
└────┬────────────┘
     │
     ▼
┌─────────────────┐
│ User's Inbox    │
└─────────────────┘
```

### 5. Google Calendar Integration Flow

```
┌─────────────┐
│    User     │
└─────┬───────┘
      │
      ▼
┌─────────────────────┐
│ Click "Connect      │
│ Google Calendar"    │
└─────┬───────────────┘
      │
      ▼
┌─────────────────────────────┐
│ OAuth2 Flow                 │
│ ┌─────────────────────────┐ │
│ │ 1. Redirect To Google   │ │
│ │ 2. User Grants Access   │ │
│ │ 3. Receive Tokens       │ │
│ │ 4. Store In Database    │ │
│ └─────────────────────────┘ │
└─────┬───────────────────────┘
      │
      ▼
┌─────────────────────┐
│ Booking Made        │
└─────┬───────────────┘
      │
      ▼
┌─────────────────────────────┐
│ Create Calendar Event       │
│ ┌─────────────────────────┐ │
│ │ - Use Stored Tokens     │ │
│ │ - Call Calendar API     │ │
│ │ - Create Event          │ │
│ │ - Save Event ID         │ │
│ └─────────────────────────┘ │
└─────────────────────────────┘
```

## Database Schema Diagram

```
┌──────────────────┐
│      Users       │
├──────────────────┤
│ Id (PK)          │
│ Username         │◄───┐
│ Email            │    │
│ Role             │    │
│ Password         │    │
│ PhoneNumber      │    │
│ GoogleTokens     │    │
└──────────────────┘    │
         │              │
         │              │
    ┌────┴────┐         │
    │         │         │
    ▼         ▼         │
┌─────────┐ ┌─────────┐ │
│ Doctor  │ │ Patient │ │
│ Profile │ │ Profile │ │
├─────────┤ ├─────────┤ │
│ User FK │ │ User FK │ │
│ Special │ │ DOB     │ │
│ Exp     │ │ Gender  │ │
│ Qualify │ │ Address │ │
│ Fee     │ │ Contact │ │
└─────────┘ └─────────┘ │
                        │
┌───────────────────────┼──────────┐
│                       │          │
▼                       │          ▼
┌──────────────────┐    │    ┌─────────────┐
│ Availability     │    │    │Appointments │
│     Slots        │    │    ├─────────────┤
├──────────────────┤    │    │ Patient FK ─┼──┘
│ Id (PK)          │    │    │ Doctor FK  ─┼──┐
│ Doctor FK        │◄───┘    │ TimeSlot FK │◄─┤
│ Date             │         │ Date        │  │
│ StartTime        │         │ Status      │  │
│ EndTime          │         │ Symptoms    │  │
│ IsBooked         │         │ EventIds    │  │
└──────────────────┘         └─────────────┘  │
         ▲                                    │
         └────────────────────────────────────┘
```

## Security Architecture

```
┌─────────────────────────────────────────┐
│         Security Layers                 │
├─────────────────────────────────────────┤
│                                         │
│  1. Network Layer                       │
│     - HTTPS/SSL                         │
│     - Firewall Rules                    │
│                                         │
│  2. Application Layer                   │
│     - Django Security Middleware        │
│     - CSRF Protection                   │
│     - XSS Prevention                    │
│     - SQL Injection Prevention          │
│                                         │
│  3. Authentication Layer                │
│     - Password Hashing (PBKDF2)         │
│     - Session Management                │
│     - OAuth2 (Google)                   │
│                                         │
│  4. Authorization Layer                 │
│     - Role-Based Access Control         │
│     - Permission Checks                 │
│     - User-Data Isolation               │
│                                         │
│  5. Data Layer                          │
│     - Database Encryption               │
│     - Secure Connections (SSL)          │
│     - Input Validation                  │
│                                         │
└─────────────────────────────────────────┘
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Load Balancer                        │
└────────────────────┬────────────────────────────────────┘
                     │
          ┌──────────┼──────────┐
          │          │          │
          ▼          ▼          ▼
    ┌─────────┐ ┌─────────┐ ┌─────────┐
    │  Web    │ │  Web    │ │  Web    │
    │ Server  │ │ Server  │ │ Server  │
    │  (1)    │ │  (2)    │ │  (3)    │
    └────┬────┘ └────┬────┘ └────┬────┘
         │           │           │
         └───────────┼───────────┘
                     │
          ┌──────────┼──────────┐
          │          │          │
          ▼          ▼          ▼
    ┌─────────┐ ┌──────────┐ ┌──────────┐
    │Database │ │Serverless│ │  Google  │
    │(Primary)│ │  Email   │ │ Calendar │
    └────┬────┘ │ Service  │ │   API    │
         │      └──────────┘ └──────────┘
         ▼
    ┌─────────┐
    │Database │
    │(Replica)│
    └─────────┘
```

## Technology Stack Visualization

```
┌─────────────────────────────────────────────┐
│             Frontend Layer                  │
│  - HTML5                                    │
│  - CSS3 (Bootstrap 5)                       │
│  - JavaScript (Vanilla)                     │
└─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────┐
│            Backend Layer                    │
│  - Django 4.2.7                             │
│  - Python 3.9+                              │
│  - Django ORM                               │
└─────────────────────────────────────────────┘
                    │
        ┌───────────┼───────────┐
        ▼           ▼           ▼
┌──────────┐ ┌──────────┐ ┌──────────┐
│PostgreSQL│ │Serverless│ │  Google  │
│          │ │Node.js   │ │   APIs   │
│  (DB)    │ │(Email)   │ │(Calendar)│
└──────────┘ └──────────┘ └──────────┘
```

---

**This Architecture Provides**:
- ✅ Scalability
- ✅ Security
- ✅ Maintainability
- ✅ High Availability
- ✅ Performance
