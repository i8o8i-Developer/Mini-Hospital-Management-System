# Serverless Email Service Documentation

## Overview

This Is A Serverless Email Notification Service Built With Serverless Framework And Node.js. It Handles Email Notifications For The Hospital Management System.

## Architecture

- **Framework**: Serverless Framework 3.x
- **Runtime**: Node.js 18.x
- **Email Library**: Nodemailer
- **Local Testing**: serverless-offline

## Supported Actions

### 1. SIGNUP_WELCOME

Sends Welcome Email When A New User Registers.

**Required Fields**:
- `action`: "SIGNUP_WELCOME"
- `to_email`: Recipient Email Address
- `user_name`: Full Name Of User
- `role`: User Role (Doctor/Patient)

**Example Request**:
```json
{
  "action": "SIGNUP_WELCOME",
  "to_email": "john.doe@example.com",
  "user_name": "John Doe",
  "role": "Doctor"
}
```

**Email Template**: Professional Welcome Message With Role-Specific Features

### 2. BOOKING_CONFIRMATION

Sends Appointment Confirmation To Both Patient And Doctor.

**Required Fields**:
- `action`: "BOOKING_CONFIRMATION"
- `patient_email`: Patient Email Address
- `patient_name`: Patient Full Name
- `doctor_email`: Doctor Email Address
- `doctor_name`: Doctor Full Name
- `appointment_date`: Date Of Appointment
- `appointment_time`: Time Slot String

**Example Request**:
```json
{
  "action": "BOOKING_CONFIRMATION",
  "patient_email": "jane.smith@example.com",
  "patient_name": "Jane Smith",
  "doctor_email": "dr.john@example.com",
  "doctor_name": "Dr. John Doe",
  "appointment_date": "2025-12-10",
  "appointment_time": "10:00 AM - 11:00 AM"
}
```

**Email Template**: Detailed Appointment Information With Calendar Ready Format

## API Endpoint

### Send Email

**POST** `/send-email`

**Request Body**: JSON
**Response**: JSON

**Success Response**:
```json
{
  "success": true,
  "message": "Email Sent Successfully To user@example.com"
}
```

**Error Response**:
```json
{
  "success": false,
  "message": "Error Description",
  "error": "Detailed Error Message"
}
```

## Configuration

### Environment Variables

Required In `.env` File:

```env
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USER=Your-Email@gmail.com
EMAIL_PASSWORD=Your-App-Password
```

### serverless.yml Configuration

```yaml
provider:
  name: aws
  runtime: nodejs18.x
  environment:
    EMAIL_HOST: ${env:EMAIL_HOST}
    EMAIL_PORT: ${env:EMAIL_PORT}
    EMAIL_USER: ${env:EMAIL_USER}
    EMAIL_PASSWORD: ${env:EMAIL_PASSWORD}
```

## Local Development

### Install Dependencies

```powershell
npm install
```

### Start Local Server

```powershell
npm start
```

Service Runs On: `http://localhost:3000`

### Test Endpoint

```powershell
curl -X POST http://localhost:3000/send-email `
  -H "Content-Type: application/json" `
  -d '{
    "action": "SIGNUP_WELCOME",
    "to_email": "test@example.com",
    "user_name": "Test User",
    "role": "Patient"
  }'
```

## Deployment

### Deploy To AWS Lambda

```powershell
serverless deploy
```

### Deploy To Specific Stage

```powershell
serverless deploy --stage production
```

### View Logs

```powershell
serverless logs -f SendEmail --tail
```

## Email Templates

### Welcome Email Features

- Professional Header With Hospital Branding
- Personalized Greeting
- Role-Specific Feature List
- Footer With Copyright

### Booking Confirmation Features

- Clear Appointment Details
- Doctor/Patient Information
- Date And Time Prominently Displayed
- Reminder Instructions
- Contact Information

## SMTP Configuration

### Gmail Setup

1. Enable 2-Factor Authentication
2. Generate App Password
3. Use App Password In Environment Variables

### Other SMTP Providers

Update Environment Variables:

```env
EMAIL_HOST=smtp.yourdomain.com
EMAIL_PORT=587
EMAIL_USER=noreply@yourdomain.com
EMAIL_PASSWORD=your-smtp-password
```

## Error Handling

The Service Handles:

- Missing Required Fields (400)
- Invalid Action Types (400)
- SMTP Connection Errors (500)
- Authentication Failures (500)

All Errors Are Logged And Returned With Detailed Messages.

## Performance

- **Cold Start**: ~2-3 Seconds
- **Warm Execution**: ~200-500ms
- **Timeout**: 30 Seconds (Configurable)
- **Memory**: 1024 MB (Default)

## Security Best Practices

1. ✅ Never Commit `.env` Files
2. ✅ Use App-Specific Passwords
3. ✅ Enable TLS For SMTP
4. ✅ Validate All Input Data
5. ✅ Use Environment Variables For Secrets

## Monitoring

### CloudWatch Logs (Production)

Logs Are Automatically Sent To CloudWatch When Deployed To AWS.

### Local Logs

Check Console Output When Running Locally.

## Extending The Service

### Add New Email Action

1. Create Template Function In `Handler.js`:

```javascript
const get_new_action_template = (params) => {
  return {
    subject: 'Your Subject',
    html: `Your HTML Template`
  };
};
```

2. Add Case In Switch Statement:

```javascript
case 'NEW_ACTION':
  email_template = get_new_action_template(body);
  break;
```

3. Update Documentation With New Action

## Testing

### Manual Testing

Use The Provided Test Scripts Or Curl Commands.

### Integration Testing

The Django Application Automatically Calls The Service Endpoints.

## Troubleshooting

### Issue: Emails Not Sending

**Check**:
1. Environment Variables Are Set Correctly
2. App Password Is Valid
3. SMTP Port Is Not Blocked By Firewall
4. Service Is Running On Port 3000

### Issue: 401 Unauthorized

**Solution**:
- Regenerate Gmail App Password
- Verify EMAIL_USER And EMAIL_PASSWORD Match

### Issue: Connection Timeout

**Solution**:
- Check Network Connection
- Verify SMTP Host And Port
- Ensure Firewall Allows Outbound SMTP

## Cost Estimation (AWS)

- **Free Tier**: 1M Requests/Month
- **Beyond Free Tier**: $0.20 Per 1M Requests
- **Typical Usage**: ~100-1000 Emails/Day = Free

## Future Enhancements

- [ ] Email Templates In Separate Files
- [ ] HTML/Plain Text Dual Format
- [ ] Email Queue System
- [ ] Retry Logic For Failed Emails
- [ ] Email Analytics/Tracking
- [ ] Multiple Language Support
- [ ] Custom Templates Per Hospital

---

**For Support**: Check Main README.md Or Contact System Administrator
