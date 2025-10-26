# 🩸 Blood Bank Management System

A comprehensive Django-based Blood Bank Management System with an intelligent blood request recommendation system.

## ✨ Features

### Core Functionality
- **Donor Registration & Management**: Complete donor registration with health screening
- **Blood Request System**: Patients/hospitals can request specific blood types
- **Intelligent Recommendation Engine**: Automatically finds compatible donors
- **Notification System**: Email notifications to donors (offline console output)
- **Request Tracking**: Complete request lifecycle management
- **Admin Interface**: Full Django admin integration

### Blood Request Recommendation System
- **Compatibility Matching**: Finds donors with compatible blood groups
- **Availability Filtering**: Only shows available and eligible donors
- **Health Screening**: Filters out donors with health conditions
- **Contact Management**: Tracks which donors have been contacted
- **Status Tracking**: Monitors request progress and donor responses

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Django 2.2.8
- Virtual environment (recommended)

### Installation

1. **Clone/Download the project**
   ```bash
   cd blood-bank-management-system-django
   ```

2. **Activate virtual environment**
   ```bash
   # Windows
   .\venv\Scripts\Activate.ps1
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirement.text
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Populate sample data (optional)**
   ```bash
   python manage.py populate_sample_data
   ```

6. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Blood requests: http://127.0.0.1:8000/blood-request/

## 🏗️ System Architecture

### Models

#### DonorList (dreg/models.py)
- Complete donor information including health screening
- Availability status and contact preferences
- Eligibility checking based on health conditions

#### BloodRequest (bloodrequest/models.py)
- Request details (requester, blood group, quantity, urgency)
- Status tracking and notes
- Many-to-many relationship with donors through DonorRequest

#### DonorRequest (bloodrequest/models.py)
- Tracks donor-request relationships
- Contact status and response tracking
- Notes and communication history

### Views & URLs

#### Blood Request Flow
1. **Request Form** (`/blood-request/new/`)
   - Collects requester information and blood requirements
   - Validates input and creates BloodRequest record

2. **Donor Recommendations** (`/blood-request/request/<id>/`)
   - Shows compatible and available donors
   - Displays donor contact information
   - Provides "Send Request" buttons

3. **Send Notifications** (`/blood-request/request/<id>/contact/<donor_id>/`)
   - Sends email notification to donor
   - Updates contact status and history
   - Tracks communication attempts

4. **Request Status** (`/blood-request/request/<id>/status/`)
   - Shows complete request details
   - Displays contact history with all donors
   - Tracks response status

### Blood Group Compatibility

The system uses medical blood group compatibility rules:

| Requested Blood Group | Compatible Donor Groups |
|----------------------|-------------------------|
| A+ | A+, A-, O+, O- |
| A- | A-, O- |
| B+ | B+, B-, O+, O- |
| B- | B-, O- |
| AB+ | A+, A-, B+, B-, AB+, AB-, O+, O- |
| AB- | A-, B-, AB-, O- |
| O+ | O+, O- |
| O- | O- |

## 🎨 User Interface

### Bootstrap Integration
- Responsive design with Bootstrap 4
- Modern card-based layout
- Color-coded urgency levels
- Interactive buttons and forms

### Key Pages
- **Home**: Main landing page with navigation
- **Blood Request Form**: Clean, user-friendly request form
- **Donor Recommendations**: Grid layout showing available donors
- **Request Status**: Detailed tracking and history
- **Request List**: Overview of all blood requests

## 📧 Notification System

### Email Configuration
- Uses Django's console email backend for offline development
- Emails are printed to console instead of being sent
- Configurable for production email services

### Notification Content
- Personalized donor messages
- Complete request details
- Contact information for response
- Professional formatting

## 🔧 Configuration

### Settings (bbauet/settings.py)
- SQLite database for offline use
- Static and media file configuration
- Email backend setup
- Template and app configuration

### Offline Features
- No external API dependencies
- Local file storage
- Console email output
- Self-contained operation

## 📊 Admin Interface

### BloodRequest Admin
- List view with filtering and search
- Detailed form with field grouping
- Status tracking and management

### DonorRequest Admin
- Contact history management
- Response tracking
- Communication notes

### DonorList Admin
- Complete donor management
- Availability status updates
- Health screening results

## 🧪 Testing

### Sample Data
Run the management command to populate test data:
```bash
python manage.py populate_sample_data
```

This creates 8 sample donors with different blood groups and contact preferences.

### Manual Testing
1. Create a blood request through the form
2. View donor recommendations
3. Send notifications to donors
4. Check request status and history
5. Verify email output in console

## 🚀 Production Deployment

### Email Configuration
Update settings.py for production:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'your-smtp-server.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@domain.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

### Database
- Consider PostgreSQL for production
- Update DATABASES setting in settings.py
- Run migrations on production database

### Static Files
- Configure STATIC_ROOT for production
- Use a web server (nginx/Apache) for static files
- Consider CDN for media files

## 🔒 Security Considerations

- CSRF protection enabled
- Input validation on all forms
- SQL injection protection through Django ORM
- XSS protection through template escaping
- Admin interface access control

## 📝 API Endpoints

| URL | Method | Description |
|-----|--------|-------------|
| `/blood-request/` | GET | List all blood requests |
| `/blood-request/new/` | GET/POST | Create new blood request |
| `/blood-request/request/<id>/` | GET | View donor recommendations |
| `/blood-request/request/<id>/status/` | GET | View request status |
| `/blood-request/request/<id>/contact/<donor_id>/` | GET | Send notification to donor |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and demonstration purposes.

## 🆘 Support

For issues or questions:
1. Check the Django documentation
2. Review the code comments
3. Test with sample data
4. Check console output for errors

## 🎯 Future Enhancements

- SMS notifications
- Mobile app integration
- Advanced donor matching algorithms
- Real-time notifications
- Donor scheduling system
- Inventory management
- Reporting and analytics

---

**Built with ❤️ using Django 2.2.8**
