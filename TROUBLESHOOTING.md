# Troubleshooting Guide

## Common Issues And Solutions

### Database Issues

#### Issue 1: PostgreSQL Connection Refused

**Symptoms**:
```
psycopg2.OperationalError: connection to server at "localhost" (127.0.0.1), port 5432 failed: Connection refused
```

**Solutions**:

1. **Check If PostgreSQL Service Is Running**
```powershell
Get-Service postgresql*
```

2. **Start The Service If Not Running**
```powershell
Start-Service postgresql-x64-18  # Adjust Version Number
```

3. **Verify Connection**
```powershell
psql -U postgres -d hospital_management
```

#### Issue 2: Password Authentication Failed

**Symptoms**:
```
FATAL: password authentication failed for user "postgres"
```

**Solutions**:

1. **Reset PostgreSQL Password**
```powershell
# Open psql With Trust Authentication
psql -U postgres

# In psql:
ALTER USER postgres WITH PASSWORD 'new_password';
\q
```

2. **Update `.env` File With Correct Password**
```env
DB_PASSWORD=new_password
```

#### Issue 3: Permission Denied For Schema Public

**Symptoms**:
```
psycopg2.ProgrammingError: permission denied for schema public
```

**Solutions**:

```powershell
# Run The Permission Fix Script
psql -U postgres -d hospital_management -f Fix_Permissions.sql

# Or Manually Grant Permissions
psql -U postgres -d hospital_management
```

```sql
GRANT ALL PRIVILEGES ON SCHEMA public TO hms_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO hms_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO hms_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO hms_user;
```

### Python/Django Issues

#### Issue 4: psycopg2-binary Installation Failed

**Symptoms**:
```
error: Microsoft Visual C++ 14.0 is required
```

**Solutions**:

1. **Use Pre-Compiled Binary**
```powershell
pip install psycopg2-binary --only-binary=psycopg2-binary
```

2. **Try Alternative Driver**
```powershell
pip install pg8000
```

3. **Update Requirements.txt**
Remove version constraints from `psycopg2-binary`.

#### Issue 5: Module Not Found Errors

**Symptoms**:
```
ModuleNotFoundError: No module named 'django'
```

**Solutions**:

1. **Ensure Virtual Environment Is Activated**
```powershell
.\.venv\Scripts\Activate
```

2. **Reinstall Requirements**
```powershell
pip install -r Requirements.txt
```

3. **Verify Python Path**
```powershell
python -c "import sys; print(sys.executable)"
```

#### Issue 6: Migrations Not Applying

**Symptoms**:
```
No changes detected
```

**Solutions**:

1. **Delete Migration Files And Recreate**
```powershell
# Backup First!
Remove-Item Accounts\migrations\0*.py
Remove-Item Appointments\migrations\0*.py

python manage.py makemigrations Accounts
python manage.py makemigrations Appointments
python manage.py migrate
```

2. **Check For Model Changes**
Ensure your model changes are saved before running makemigrations.

### Email Service Issues

#### Issue 7: Email Service Not Starting

**Symptoms**:
```
npm ERR! code ENOENT
npm ERR! syscall open
npm ERR! path C:\...\package.json
```

**Solutions**:

1. **Ensure You're In Correct Directory**
```powershell
cd ServerlessEmailService
pwd  # Verify Path
```

2. **Reinstall Dependencies**
```powershell
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json
npm install
```

3. **Check Node.js Installation**
```powershell
node --version
npm --version
```

#### Issue 8: Lambda Timeout (504 Error)

**Symptoms**:
```
[504] - Lambda timeout
```

**Solutions**:

1. **Increase Timeout In serverless.yml**
```yaml
functions:
  SendEmail:
    handler: Handler.send_email
    timeout: 30  # Increased From Default 6 Seconds
```

2. **Check SMTP Connection**
Ensure Gmail App Password Is Correct.

3. **Simplify Email Transporter**
Use Gmail Service Configuration:
```javascript
const create_transporter = () => {
  return nodemailer.createTransport({
    service: 'gmail',
    auth: {
      user: process.env.EMAIL_USER,
      pass: process.env.EMAIL_PASSWORD,
    },
  });
};
```

#### Issue 9: Emails Not Sending

**Symptoms**:
```
Failed To Send Email: Authentication Failed
```

**Solutions**:

1. **Verify Gmail App Password**
   - Go To: https://myaccount.google.com/apppasswords
   - Generate New App Password
   - Update `.env` File In ServerlessEmailService

2. **Check 2FA Is Enabled**
   Gmail Requires 2-Factor Authentication For App Passwords

3. **Verify Environment Variables Are Loading**
```powershell
# Check Console Output When Starting npm start
# Should See: "DOTENV: Loading environment variables from .env:"
```

4. **Test SMTP Connection Manually**
```javascript
// Create test file: test_email.js
const nodemailer = require('nodemailer');
require('dotenv').config();

const transporter = nodemailer.createTransport({
  service: 'gmail',
  auth: {
    user: process.env.EMAIL_USER,
    pass: process.env.EMAIL_PASSWORD,
  },
});

transporter.sendMail({
  from: process.env.EMAIL_USER,
  to: 'test@example.com',
  subject: 'Test',
  text: 'Test Email',
}, (error, info) => {
  if (error) console.error('Error:', error);
  else console.log('Success:', info);
});
```

### Google Calendar Integration Issues

#### Issue 10: OAuth Redirect URI Mismatch

**Symptoms**:
```
Error 400: redirect_uri_mismatch
```

**Solutions**:

1. **Add Correct Redirect URI In Google Cloud Console**
   - Go To: https://console.cloud.google.com/apis/credentials
   - Edit OAuth 2.0 Client
   - Add: `http://localhost:8000/auth/google/callback/`
   - Save Changes

2. **Verify `.env` Configuration**
```env
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback/
```

#### Issue 11: Access Denied (Error 403)

**Symptoms**:
```
Error 403: access_denied
MiniHMS has not completed the Google verification process
```

**Solutions**:

1. **Add Test Users**
   - Go To: https://console.cloud.google.com/apis/credentials/consent
   - Click "ADD USERS"
   - Add Your Email Address
   - Save

2. **Keep App In Testing Mode**
   Don't publish the app unless you need external users.

#### Issue 12: Insecure Transport Error

**Symptoms**:
```
(insecure_transport) OAuth 2 MUST utilize https
```

**Solutions**:

**Already Fixed In Code** - The settings.py includes:
```python
if DEBUG:
    import os
    os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'
```

This allows HTTP for local development.

### Port Conflicts

#### Issue 13: Port 8000 Already In Use

**Symptoms**:
```
Error: That port is already in use
```

**Solutions**:

1. **Find Process Using Port**
```powershell
netstat -ano | findstr :8000
```

2. **Kill The Process**
```powershell
taskkill /PID <process_id> /F
```

3. **Use Alternative Port**
```powershell
python manage.py runserver 8080
```

#### Issue 14: Port 3000 Already In Use

**Solutions**:

1. **Find And Kill Process**
```powershell
netstat -ano | findstr :3000
taskkill /PID <process_id> /F
```

2. **Change Port In serverless.yml**
```yaml
custom:
  serverless-offline:
    httpPort: 3001  # Use Different Port
```

Don't forget to update Django `.env`:
```env
SERVERLESS_EMAIL_ENDPOINT=http://localhost:3001/dev/send-email
```

### Environment Variable Issues

#### Issue 15: Environment Variables Not Loading

**Symptoms**:
Variables are undefined or using default values.

**Solutions**:

1. **Verify `.env` File Location**
   - Django: Should be in project root
   - Serverless: Should be in ServerlessEmailService folder

2. **Check File Name**
   - Must be exactly `.env` (with dot)
   - Not `.env.txt` or `env`

3. **Verify File Encoding**
   - Should be UTF-8
   - No BOM (Byte Order Mark)

4. **Restart Services After Changes**
   - Stop Django server (Ctrl+C)
   - Stop Email service (Ctrl+C)
   - Restart both

5. **Check For Syntax Errors In `.env`**
```env
# ✅ Correct
DB_PASSWORD=mypassword123

# ❌ Wrong (Spaces around =)
DB_PASSWORD = mypassword123

# ❌ Wrong (Quotes when not needed)
DB_PASSWORD="mypassword123"
```

### Static Files Issues

#### Issue 16: CSS/JS Not Loading

**Symptoms**:
Page loads but styling is missing.

**Solutions**:

1. **Collect Static Files**
```powershell
python manage.py collectstatic
```

2. **Check DEBUG Setting**
Ensure `DEBUG=True` in `.env` for development.

3. **Verify STATIC_URL Configuration**
In settings.py:
```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'Static']
```

4. **Check Template Path**
Ensure using `{% load static %}` and `{% static 'Css/Style.css' %}`

### Performance Issues

#### Issue 17: Slow Database Queries

**Solutions**:

1. **Enable Query Logging**
Add to settings.py:
```python
LOGGING = {
    'version': 1,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django.db.backends': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

2. **Add Database Indexes**
Check models for missing indexes on foreign keys.

3. **Use select_related() and prefetch_related()**
For reducing database queries.

#### Issue 18: High Memory Usage

**Solutions**:

1. **Limit Query Results**
```python
# Instead of:
appointments = Appointment.objects.all()

# Use:
appointments = Appointment.objects.all()[:100]
```

2. **Use Iterator For Large Datasets**
```python
for appointment in Appointment.objects.iterator():
    # Process
```

3. **Monitor Memory**
```powershell
Get-Process python | Select-Object WorkingSet, VirtualMemorySize
```

## Getting Help

If you still encounter issues:

1. **Check Documentation**
   - [README.md](README.md) - General Overview
   - [SETUP.md](SETUP.md) - Detailed Setup Instructions
   - [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Command Reference

2. **Review Error Logs**
   - Django Console Output
   - Email Service Console Output
   - PostgreSQL Logs

3. **Search Error Messages**
   - Copy exact error message
   - Search on Stack Overflow
   - Check Django/Serverless documentation

4. **Enable Debug Mode**
   ```env
   DEBUG=True
   ```

5. **Create Minimal Reproducible Example**
   - Isolate the issue
   - Test with minimal code
   - Document steps to reproduce

---

**Most Common Quick Fixes**:
- ✅ Restart PostgreSQL Service
- ✅ Activate Virtual Environment
- ✅ Reinstall Dependencies
- ✅ Check `.env` File Configuration
- ✅ Verify Ports Are Not In Use
- ✅ Update Environment Variables After Changes