# Lead Generation Agent

A comprehensive Lead Generation Web Application built with Flask, MySQL, and intelligent lead classification.

## Features

- **Excel/CSV Upload**: Upload customer enquiry files with automatic parsing and normalization
- **AI-Powered Classification**: Intelligent lead categorization into Hot, Warm, and Cold leads
- **Email Template Generation**: Automatic email template creation based on lead category
- **Dashboard & Analytics**: Real-time statistics and lead management dashboard
- **Data Export**: Download processed leads with classifications and email templates
- **Responsive Design**: Modern, mobile-friendly interface

## Installation

### Prerequisites

- Python 3.8+
- MySQL 8.0+
- pip (Python package manager)

### Step 1: Clone and Setup

```bash
# Create project directory
mkdir lead_generation_agent
cd lead_generation_agent

# Install Python dependencies
pip install -r requirements.txt
```

### Step 2: Database Setup

1. **Install MySQL** and create database:

```sql
CREATE DATABASE lead_generation CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. **Run the database schema**:

```bash
mysql -u root -p lead_generation < database_schema.sql
```

3. **Update database credentials** in `app.py` or use environment variables:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://username:password@localhost/lead_generation'
```

### Step 3: Configuration

1. **Copy environment file**:

```bash
cp .env.example .env
```

2. **Update .env file** with your configuration:

```env
SECRET_KEY=your-secret-key
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=lead_generation
```

### Step 4: Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Usage

### 1. Upload Leads

1. Navigate to **Upload Leads** page
2. Select an Excel/CSV file with the following columns:
   - `name` (required)
   - `email` (required)
   - `phone` (optional)
   - `course_interest` (optional)
   - `notes` (optional)

### 2. Lead Classification

The system automatically classifies leads based on keywords:

- **Hot Leads**: immediately, urgent, interested, ready, ASAP
- **Warm Leads**: considering, information, details, demo, schedule
- **Cold Leads**: exploring, maybe, future, thinking, not sure

### 3. Email Templates

Automatic email generation for each category:

- **Hot**: Urgent action-driven emails with immediate enrollment options
- **Warm**: Informative nurturing emails with course details
- **Cold**: Trust-building introductory emails

### 4. Dashboard

View real-time statistics:
- Total leads by category
- Recent activity
- Lead distribution charts
- Quick access to recent leads

## File Structure

```
lead_generation_agent/
├── app.py                  # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── database_schema.sql    # MySQL database schema
├── create_sample_data.py  # Sample data generator
├── templates/             # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── upload.html       # Upload page
│   ├── dashboard.html    # Dashboard
│   ├── results.html      # All leads view
│   └── lead_detail.html  # Individual lead view
├── static/
│   └── styles.css        # Custom CSS styles
└── uploads/              # File upload directory
```

## API Endpoints

### Core Endpoints

- `GET /` - Home page
- `GET /upload` - Upload form
- `POST /upload` - Process uploaded file
- `GET /dashboard` - Admin dashboard
- `GET /results` - View all leads
- `GET /lead/<id>` - View specific lead
- `GET /download` - Export all leads

### API Endpoints

- `GET /api/leads` - JSON API for all leads

## Lead Classification Rules

### Hot Lead Keywords
- immediately, urgent, asap, now, today
- interested, want to start, ready to join
- serious, committed, decided, confirmed

### Warm Lead Keywords
- considering, thinking about, tell me more
- information, details, schedule, demo
- free trial, course details, price

### Cold Lead Keywords
- just exploring, maybe later, not sure
- thinking, future, someday, eventually
- general inquiry, curious, browsing

## Email Templates

### Hot Lead Template
- Urgent subject line
- Immediate action opportunities
- Limited time offers
- Direct contact information
- Clear next steps

### Warm Lead Template
- Informative subject line
- Course highlights and benefits
- Detailed curriculum information
- Demo/trial opportunities
- Consultation offers

### Cold Lead Template
- Welcome messaging
- Trust-building content
- Educational resources
- Community invitation
- No-pressure approach

## Database Schema

### Main Tables

1. **leads** - Core lead information
2. **visitors** - Website visitor tracking (future feature)
3. **events** - Lead activity tracking
4. **lead_sources** - Source management
5. **scoring_rules** - Dynamic scoring configuration

### Key Features

- Automatic indexing for performance
- Foreign key constraints
- Triggers for event logging
- Views for common queries
- Stored procedures for calculations

## Security Features

- Input validation and sanitization
- SQL injection prevention
- File upload restrictions
- CSRF protection
- Session management
- Optional PII encryption

## Customization

### Adding New Lead Categories

1. Update `LeadClassifier` class in `app.py`
2. Add new keywords to classification arrays
3. Create new email template in `EmailTemplateGenerator`
4. Update UI components to display new category

### Custom Scoring Rules

1. Modify scoring logic in `LeadClassifier.classify_lead()`
2. Add new keyword arrays
3. Adjust point values
4. Update database scoring rules

### Email Template Customization

1. Edit `EmailTemplateGenerator.generate_template()`
2. Modify template content for each category
3. Add personalization variables
4. Include company-specific information

## Deployment

### Production Deployment

1. **Update configuration**:
```python
app.config['DEBUG'] = False
app.config['SECRET_KEY'] = 'production-secret-key'
```

2. **Use production database**:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://user:pass@prod-server/db'
```

3. **Configure web server** (nginx + gunicorn):

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

4. **Set up reverse proxy** (nginx):

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Sample Data

Generate sample data for testing:

```bash
python create_sample_data.py
```

This creates `sample_leads.xlsx` with test data.

## Troubleshooting

### Common Issues

1. **Database Connection Error**:
   - Check MySQL service is running
   - Verify credentials in configuration
   - Ensure database exists

2. **File Upload Error**:
   - Check file permissions on uploads folder
   - Verify file size limits
   - Ensure supported file format

3. **Import Errors**:
   - Install all requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

### Debug Mode

Enable debug mode for development:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions:
- Check documentation
- Review troubleshooting section
- Create issue for bugs
- Submit feature requests

---

**Built with Flask, MySQL, and ❤️**