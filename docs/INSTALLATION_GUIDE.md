
# 🏔️ MINEGUARD-3D ENHANCED - COMPLETE INSTALLATION GUIDE

## 📋 Table of Contents
1. System Requirements
2. Quick Start (Recommended)
3. Manual Installation
4. Database Setup
5. Configuration
6. Running the Application
7. Troubleshooting
8. First Login

---

## 1️⃣ SYSTEM REQUIREMENTS

### Minimum Requirements:
- **OS:** Windows 10/11, Linux (Ubuntu 20.04+), or macOS 10.15+
- **Python:** 3.9 or higher
- **RAM:** 4 GB (8 GB recommended)
- **Disk Space:** 2 GB free space
- **Internet:** Required for initial setup

### Required Software:
- Python 3.9+ (with pip)
- Git (optional, for version control)
- Modern web browser (Chrome, Firefox, Edge, Safari)

### Check Python Version:
```bash
python --version
# Should show Python 3.9.x or higher
```

---

## 2️⃣ QUICK START (RECOMMENDED)

### Windows:
1. Extract the project ZIP file
2. Navigate to the project folder
3. Double-click `setup.bat`
4. Wait for installation (5-10 minutes)
5. Double-click `run.bat`
6. Browser opens automatically at http://localhost:8501

### Linux/Mac:
```bash
# Extract ZIP and navigate to folder
cd mineguard-3d-enhanced

# Make scripts executable
chmod +x setup.sh run.sh

# Run setup (only once)
./setup.sh

# Run application
./run.sh
```

---

## 3️⃣ MANUAL INSTALLATION

### Step 1: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Upgrade pip
```bash
python -m pip install --upgrade pip
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** This may take 5-10 minutes. If you encounter errors:
- Ensure you have Python 3.9+
- Try: `pip install --upgrade pip setuptools wheel`
- Install Visual C++ Build Tools (Windows only)

### Step 4: Setup Database
```bash
python database/db_setup.py
```

You should see:
```
✓ Database created
✓ Created users (admin, user1, user2, engineer1)
✓ Created 3 mines
✓ Created X sensors
✓ Generated sample data
✅ Database initialization complete!
```

### Step 5: (Optional) Download Real Datasets
```bash
python scripts/download_datasets.py
```

### Step 6: (Optional) Train Models
```bash
python scripts/train_all_models.py
```

---

## 4️⃣ DATABASE SETUP

The database is automatically created on first setup. It includes:

### Default Users:
| Username | Password | Role | Access Level |
|----------|----------|------|--------------|
| admin | admin123 | Admin | Full system control |
| user1 | user123 | User | Personal dashboard |
| user2 | user123 | User | Personal dashboard |
| engineer1 | eng123 | User | Personal dashboard |

### Sample Data:
- **3 Mines:** Dharwar Gold Mine, Singareni Collieries, Bailadila Iron Ore
- **144+ Sensors:** Temperature, Gas, Humidity, Dust, Vibration
- **24 Hours** of sample sensor readings
- **Sample Alerts** for testing

### Database Location:
- File: `database/mineguard.db`
- Type: SQLite (no external database required)

### Reset Database:
```bash
# Backup first (optional)
cp database/mineguard.db database/mineguard_backup.db

# Delete and recreate
rm database/mineguard.db
python database/db_setup.py
```

---

## 5️⃣ CONFIGURATION

### Environment Variables:
1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` file with your settings:
```env
# Required (change in production)
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here

# Optional (for SMS/Email alerts)
SMTP_HOST=smtp.gmail.com
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password

TWILIO_ACCOUNT_SID=your-sid
TWILIO_AUTH_TOKEN=your-token
TWILIO_PHONE_NUMBER=+1234567890

# Alert Thresholds (customize as needed)
TEMPERATURE_THRESHOLD=35.0
GAS_THRESHOLD=500
HUMIDITY_THRESHOLD=80.0
```

### For Gmail SMTP:
1. Enable 2-Factor Authentication
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use App Password in `.env`

### For Twilio SMS:
1. Sign up at: https://www.twilio.com/try-twilio
2. Get free trial credits
3. Add credentials to `.env`

---

## 6️⃣ RUNNING THE APPLICATION

### Method 1: One-Click Scripts
```bash
# Windows
run.bat

# Linux/Mac
./run.sh
```

### Method 2: Manual Start
```bash
# Activate virtual environment first
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

streamlit run frontend/app.py
```

### Method 3: Custom Port
```bash
streamlit run frontend/app.py --server.port 8502
```

### Access the Application:
- **URL:** http://localhost:8501
- **Login:** Use admin/admin123 or user1/user123
- **Pages:** Navigate using sidebar

---

## 7️⃣ TROUBLESHOOTING

### Problem: "Python not found"
**Solution:** Install Python 3.9+ from python.org

### Problem: "Module not found" errors
**Solution:** 
```bash
pip install -r requirements.txt
# OR install specific module
pip install streamlit
```

### Problem: Database errors
**Solution:**
```bash
# Delete and recreate database
rm database/mineguard.db
python database/db_setup.py
```

### Problem: Port already in use
**Solution:**
```bash
# Use different port
streamlit run frontend/app.py --server.port 8502
```

### Problem: Import errors
**Solution:**
```bash
# Ensure virtual environment is activated
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
```

### Problem: Slow performance
**Solution:**
- Close other applications
- Increase RAM allocation
- Reduce number of sensors in database

### Problem: Browser doesn't open
**Solution:**
- Manually open: http://localhost:8501
- Check firewall settings
- Try different browser

---

## 8️⃣ FIRST LOGIN

### Steps:
1. Open http://localhost:8501 in browser
2. Click "Login" in sidebar
3. Enter credentials:
   - Username: `admin`
   - Password: `admin123`
4. Click "LOGIN" button
5. Explore the dashboard!

### What to Try First:
1. **Admin Dashboard:** View system overview
2. **User Dashboard:** See personal monitoring
3. **3D Digital Twin:** Interactive mine visualization
4. **Video Analysis:** Upload test video/image
5. **Predictive Analytics:** View AI forecasts
6. **Reports:** Generate PDF reports

---

## 📞 SUPPORT

### Common Issues:
- Check Python version: `python --version`
- Check pip version: `pip --version`
- Verify virtual environment is activated
- Review error messages carefully

### Get Help:
1. Check this guide
2. Review README.md
3. Check error logs
4. Create GitHub issue (if open source)

---

## 🎉 SUCCESS INDICATORS

You'll know setup is successful when:
- ✅ No error messages during installation
- ✅ Database created with sample data
- ✅ Browser opens to login page
- ✅ Can login with admin credentials
- ✅ Dashboard loads with metrics
- ✅ Navigation pages accessible

---

## ⚡ QUICK COMMANDS REFERENCE

```bash
# Setup (first time only)
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python database/db_setup.py

# Run application
streamlit run frontend/app.py

# Update dependencies
pip install -r requirements.txt --upgrade

# Backup database
cp database/mineguard.db database/backup_$(date +%Y%m%d).db

# Check logs
tail -f logs/application.log  # If logging enabled

# Stop application
Ctrl+C in terminal
```

---

## 🚀 NEXT STEPS

After successful installation:
1. Change default passwords
2. Configure alert thresholds
3. Add real sensor data
4. Train custom ML models
5. Configure SMS/Email alerts
6. Deploy to production (see DEPLOYMENT_GUIDE.md)

---

## 📝 NOTES

- **Demo Mode:** Sample data is pre-loaded
- **Production:** Change all default passwords
- **Security:** Use HTTPS in production
- **Backup:** Regularly backup database
- **Updates:** Check for new versions

---

**Installation Time:** ~10-15 minutes (with fast internet)
**First-Time Setup:** ~5 minutes (database + initial exploration)
**Total:** ~20 minutes to fully operational system

---

**Built with ❤️ for Mining Safety**
