const nodemailer = require('nodemailer');
require('dotenv').config();

/**
 * Configure Email Transporter
 */
const create_transporter = () => {
  return nodemailer.createTransport({
    service: 'gmail',
    auth: {
      user: process.env.EMAIL_USER,
      pass: process.env.EMAIL_PASSWORD,
    },
  });
};

/**
 * Generate Welcome Email Template
 */
const get_welcome_email_template = (user_name, role) => {
  return {
    subject: 'Welcome To Hospital Management System',
    html: `
      <!DOCTYPE html>
      <html>
      <head>
        <style>
          body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
          .container { max-width: 600px; margin: 0 auto; padding: 20px; }
          .header { background-color: #4CAF50; color: white; padding: 20px; text-align: center; }
          .content { padding: 20px; background-color: #f9f9f9; }
          .footer { padding: 20px; text-align: center; font-size: 12px; color: #666; }
        </style>
      </head>
      <body>
        <div class="container">
          <div class="header">
            <h1>Welcome To Hospital Management System</h1>
          </div>
          <div class="content">
            <h2>Hello ${user_name}!</h2>
            <p>Thank You For Registering As A <strong>${role}</strong> In Our Hospital Management System.</p>
            <p>You Can Now:</p>
            <ul>
              ${role === 'Doctor' 
                ? '<li>Set Your Availability</li><li>Manage Your Appointments</li><li>View Patient Bookings</li>' 
                : '<li>Browse Available Doctors</li><li>Book Appointments</li><li>View Your Booking History</li>'}
            </ul>
            <p>If You Have Any Questions, Please Don't Hesitate To Contact Us.</p>
          </div>
          <div class="footer">
            <p>&copy; 2025 Hospital Management System. All Rights Reserved.</p>
          </div>
        </div>
      </body>
      </html>
    `,
  };
};

/**
 * Generate Booking Confirmation Email Template
 */
const get_booking_confirmation_template = (patient_name, doctor_name, appointment_date, appointment_time) => {
  return {
    subject: 'Appointment Confirmation - Hospital Management System',
    html: `
      <!DOCTYPE html>
      <html>
      <head>
        <style>
          body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
          .container { max-width: 600px; margin: 0 auto; padding: 20px; }
          .header { background-color: #2196F3; color: white; padding: 20px; text-align: center; }
          .content { padding: 20px; background-color: #f9f9f9; }
          .appointment-details { background-color: white; padding: 15px; border-left: 4px solid #2196F3; margin: 20px 0; }
          .footer { padding: 20px; text-align: center; font-size: 12px; color: #666; }
        </style>
      </head>
      <body>
        <div class="container">
          <div class="header">
            <h1>Appointment Confirmed</h1>
          </div>
          <div class="content">
            <h2>Hello ${patient_name}!</h2>
            <p>Your Appointment Has Been Successfully Confirmed.</p>
            <div class="appointment-details">
              <h3>Appointment Details:</h3>
              <p><strong>Doctor:</strong> ${doctor_name}</p>
              <p><strong>Date:</strong> ${appointment_date}</p>
              <p><strong>Time:</strong> ${appointment_time}</p>
            </div>
            <p>Please Arrive 10 Minutes Before Your Scheduled Time.</p>
            <p>If You Need To Cancel Or Reschedule, Please Contact Us As Soon As Possible.</p>
          </div>
          <div class="footer">
            <p>&copy; 2025 Hospital Management System. All Rights Reserved.</p>
          </div>
        </div>
      </body>
      </html>
    `,
  };
};

/**
 * Generate Doctor Notification Email Template
 */
const get_doctor_notification_template = (patient_name, doctor_name, appointment_date, appointment_time) => {
  return {
    subject: `New Appointment Booking - ${patient_name}`,
    html: `
      <!DOCTYPE html>
      <html>
      <head>
        <style>
          body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
          .container { max-width: 600px; margin: 0 auto; padding: 20px; }
          .header { background-color: #2196F3; color: white; padding: 20px; text-align: center; }
          .content { padding: 20px; background-color: #f9f9f9; }
          .appointment-details { background-color: white; padding: 15px; border-left: 4px solid #2196F3; margin: 20px 0; }
          .footer { padding: 20px; text-align: center; font-size: 12px; color: #666; }
        </style>
      </head>
      <body>
        <div class="container">
          <div class="header">
            <h1>New Appointment Booked</h1>
          </div>
          <div class="content">
            <h2>Hello ${doctor_name}!</h2>
            <p>A New Appointment Has Been Booked With You.</p>
            <div class="appointment-details">
              <h3>Appointment Details:</h3>
              <p><strong>Patient:</strong> ${patient_name}</p>
              <p><strong>Date:</strong> ${appointment_date}</p>
              <p><strong>Time:</strong> ${appointment_time}</p>
            </div>
            <p>Please Prepare For The Appointment.</p>
          </div>
          <div class="footer">
            <p>&copy; 2025 Hospital Management System. All Rights Reserved.</p>
          </div>
        </div>
      </body>
      </html>
    `,
  };
};

/**
 * Main Lambda Handler For Sending Emails
 */
module.exports.send_email = async (event) => {
  try {
    // Parse Request Body
    const body = JSON.parse(event.body);
    const { action, to_email } = body;

    if (!action || !to_email) {
      return {
        statusCode: 400,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          success: false,
          message: 'Missing Required Fields: action, to_email',
        }),
      };
    }

    // Create Email Transporter
    const transporter = create_transporter();

    let email_template;

    // Generate Email Based On Action
    switch (action) {
      case 'SIGNUP_WELCOME':
        const { user_name, role } = body;
        if (!user_name || !role) {
          return {
            statusCode: 400,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              success: false,
              message: 'Missing Required Fields For SIGNUP_WELCOME: user_name, role',
            }),
          };
        }
        email_template = get_welcome_email_template(user_name, role);
        break;

      case 'BOOKING_CONFIRMATION':
        const { patient_name, patient_email, doctor_name, doctor_email, appointment_date, appointment_time } = body;
        if (!patient_name || !doctor_name || !appointment_date || !appointment_time) {
          return {
            statusCode: 400,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              success: false,
              message: 'Missing Required Fields For BOOKING_CONFIRMATION',
            }),
          };
        }
        email_template = get_booking_confirmation_template(patient_name, doctor_name, appointment_date, appointment_time);
        
        // Send To Both Patient And Doctor
        console.log('Sending email to patient:', patient_email);
        try {
          await transporter.sendMail({
            from: process.env.EMAIL_USER,
            to: patient_email,
            subject: email_template.subject,
            html: email_template.html,
          });
          console.log('Patient Email Sent Successfully');
        } catch (emailError) {
          console.error('Failed To Send Patient Email:', emailError);
          return {
            statusCode: 500,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              success: false,
              message: `Failed To Send Patient Email: ${emailError.message}`,
            }),
          };
        }
        
        if (doctor_email) {
          console.log('Sending Email To Doctor:', doctor_email);
          try {
            const doctor_template = get_doctor_notification_template(patient_name, doctor_name, appointment_date, appointment_time);
            await transporter.sendMail({
              from: process.env.EMAIL_USER,
              to: doctor_email,
              subject: doctor_template.subject,
              html: doctor_template.html,
            });
            console.log('Doctor Email Sent Successfully');
          } catch (emailError) {
            console.error('Failed To Send Doctor Email:', emailError);
            // Don't Fail The Whole Request If Doctor Email Fails
          }
        }
        
        return {
          statusCode: 200,
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            success: true,
            message: 'Booking Confirmation Emails Sent Successfully',
          }),
        };

      default:
        return {
          statusCode: 400,
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            success: false,
            message: `Unknown Action: ${action}`,
          }),
        };
    }

    // Send Email
    await transporter.sendMail({
      from: process.env.EMAIL_USER,
      to: to_email,
      subject: email_template.subject,
      html: email_template.html,
    });

    return {
      statusCode: 200,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        success: true,
        message: `Email Sent Successfully To ${to_email}`,
      }),
    };
  } catch (error) {
    console.error('Error Sending Email:', error);
    return {
      statusCode: 500,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        success: false,
        message: 'Failed To Send Email',
        error: error.message,
      }),
    };
  }
};