# 🏔️ MineGuard-3D Enhanced v2.0

**Professional AI-Powered Mining Safety Monitoring System with 3D Digital Twin**

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.14+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 🎯 Overview

MineGuard-3D Enhanced is a cutting-edge, production-ready mining safety monitoring system that combines:
- ✅ **Real-time multi-hazard detection** (temperature, gas, dust, rockfall)
- ✅ **AI-powered predictive analytics** (forecast hazards 2-4 hours ahead)
- ✅ **3D interactive digital twin** with live sensor visualization
- ✅ **Video/Image CNN detection** for rockfall identification
- ✅ **Multi-user enterprise system** (Admin/User roles)
- ✅ **Voice, SMS, and email alerts**
- ✅ **Multi-mine network support**
- ✅ **Automated PDF reports**

---

## 🚀 Quick Start (Windows)

### One-Click Setup:
1. **Download** the project
2. **Double-click** `setup.bat`
3. Wait 5-10 minutes for installation
4. **Double-click** `run.bat` to start

### Manual Setup:
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
venv\Scripts\activate.bat

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup database
python database/db_setup.py

# 5. Run application
streamlit run frontend/app.py
```

---

## 🐧 Quick Start (Linux/Mac)

```bash
# One-click setup
chmod +x setup.sh
./setup.sh

# One-click run
chmod +x run.sh
./run.sh
```

---

## 📦 Project Structure

```
mineguard-3d-enhanced/
├── setup.bat                  # Windows setup script
├── setup.sh                   # Linux/Mac setup script
├── run.bat                    # Windows run script
├── run.sh                     # Linux/Mac run script
├── requirements.txt           # Python dependencies
├── .env.example              # Configuration template
│
├── frontend/                  # Streamlit UI
│   ├── app.py                # Main application
│   ├── pages/                # Multi-page app
│   │   ├── 1_🔐_Login.py
│   │   ├── 2_👤_Register.py
│   │   ├── 3_🎯_Admin_Dashboard.py
│   │   ├── 4_📊_User_Dashboard.py
│   │   ├── 5_🎥_Video_Analysis.py
│   │   ├── 6_🌐_3D_Digital_Twin.py
│   │   └── ...
│   ├── components/           # Reusable UI components
│   └── styles/              # CSS animations
│
├── backend/                  # Core logic
│   ├── auth/                # Authentication
│   ├── models/              # ML models
│   ├── data/                # Data processing
│   ├── video_processing/    # Video analysis
│   ├── api/                 # API endpoints
│   ├── realtime/            # WebSocket handlers
│   └── notifications/       # Alerts system
│
├── database/                # SQLite database
├── datasets/                # Real & synthetic data
├── trained_models/          # Pre-trained ML models
├── docs/                    # Documentation
└── tests/                   # Unit tests
```

---

## ✨ Features

### 🔐 Authentication & Access Control
- Secure login/registration system
- JWT-based session management
- Role-based access (Admin/User)
- Password encryption with bcrypt

### 📊 Real-Time Monitoring
- Live sensor data visualization
- WebSocket-based updates
- Multi-hazard detection
- Color-coded alert system

### 🧠 AI & Machine Learning
- **Hazard Detection**: Random Forest, XGBoost models
- **Predictive Analytics**: LSTM time-series forecasting
- **Video Detection**: CNN for rockfall identification
- **Real Datasets**: Kaggle mining sensors + UCI data

### 🌐 3D Digital Twin
- Interactive 3D mine visualization
- Real-time sensor mapping
- Heat maps and particle effects
- Video export functionality

### 🔔 Alert System
- Voice alerts (Text-to-Speech)
- SMS notifications (Twilio)
- Email alerts (SMTP)
- In-app notifications

### 📈 Analytics & Reports
- Predictive hazard forecasting
- Historical trend analysis
- Automated PDF report generation
- Excel/CSV data export

### 🏢 Enterprise Features
- Multi-mine network dashboard
- User management (Admin)
- Activity audit logs
- Compliance reporting

---

## 🎮 Usage

### Default Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

**Test User Account:**
- Username: `user1`
- Password: `user123`

### Admin Dashboard
- View all mines and sensors
- Manage users and permissions
- Generate system-wide reports
- Configure alert thresholds

### User Dashboard
- View assigned mining zones
- Monitor personal alerts
- Access historical data
- Generate zone reports

### Video Analysis
- Upload video/image files
- Detect rockfall using CNN
- View detection confidence scores
- Export analyzed results

### 3D Digital Twin
- Interactive 3D mine model
- Real-time sensor visualization
- Simulate "what-if" scenarios
- Export presentation videos

---

## 🔧 Configuration

Edit `.env` file to customize:

```env
# Alert Thresholds
TEMPERATURE_THRESHOLD=35.0
GAS_THRESHOLD=500
HUMIDITY_THRESHOLD=80.0

# Enable/Disable Features
ENABLE_SMS_ALERTS=True
ENABLE_VOICE_ALERTS=True
ENABLE_PREDICTIVE_ANALYTICS=True
```

---

## 📚 Documentation

- [Setup Guide](docs/SETUP_GUIDE.md)
- [User Manual](docs/USER_MANUAL.md)
- [API Documentation](docs/API_DOCUMENTATION.md)
- [Presentation Script](docs/PRESENTATION_SCRIPT.md)
- [Deployment Guide](docs/DEPLOYMENT_GUIDE.md)

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=backend tests/
```

---

## 🚀 Deployment

### Local Deployment
```bash
streamlit run frontend/app.py --server.port 8501
```

### Docker Deployment
```bash
docker build -t mineguard3d .
docker run -p 8501:8501 mineguard3d
```

### Cloud Deployment (Streamlit Cloud)
1. Push to GitHub
2. Connect to Streamlit Cloud
3. Deploy from `frontend/app.py`

---

## 🛠️ Tech Stack

**Frontend:**
- Streamlit (UI Framework)
- Plotly (Interactive Charts)
- CSS3 (Animations)

**Backend:**
- Python 3.9+
- FastAPI (API)
- SQLAlchemy (ORM)

**Machine Learning:**
- TensorFlow/Keras (Deep Learning)
- Scikit-learn (ML Models)
- OpenCV (Computer Vision)
- YOLOv8 (Object Detection)

**Database:**
- SQLite (Primary)
- Redis (Optional - Real-time)

---

## 📊 Dataset Sources

1. **Kaggle Smart Helmet Sensor Dataset** - Real mining sensor data
2. **UCI Environmental Sensors** - Temperature, humidity, CO2
3. **Enhanced Synthetic Data** - Generated for missing hazard scenarios

---

## 🎓 Academic Context

**Project Type:** Final Year Engineering Project  
**Domain:** AI/ML + IoT + Computer Vision  
**Use Case:** Mining Safety & Hazard Prevention  
**Innovation:** Real-time 3D digital twin + Predictive AI

---

## 🤝 Contributing

This is an academic project. For queries or collaboration:
- Create an issue on GitHub
- Contact: [Your Email/GitHub]

---

## 📄 License

MIT License - See LICENSE file

---

## 🎉 Acknowledgments

- Mining safety research papers
- Open-source ML community
- Streamlit framework team
- Dataset providers (Kaggle, UCI)

---

## 📞 Support

For setup issues or questions:
1. Check [Setup Guide](docs/SETUP_GUIDE.md)
2. Review [FAQ](docs/FAQ.md)
3. Create GitHub issue

---

**Built with ❤️ for Mining Safety**
