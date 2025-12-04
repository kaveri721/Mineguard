
"""
Database Models for MineGuard-3D Enhanced
SQLAlchemy ORM models for users, alerts, mines, sensors, etc.
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()


class User(Base):
    """User model for authentication"""
    __tablename__ = 'users'

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(100))
    role = Column(String(20), default='user')  # 'admin' or 'user'
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime)
    phone = Column(String(20))
    department = Column(String(50))

    # Relationships
    alerts = relationship('Alert', back_populates='user', cascade='all, delete-orphan')
    activity_logs = relationship('ActivityLog', back_populates='user', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<User(username='{self.username}', role='{self.role}')>"

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'role': self.role,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None,
            'phone': self.phone,
            'department': self.department
        }


class Mine(Base):
    """Mine model for different mining sites"""
    __tablename__ = 'mines'

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False, unique=True)
    location = Column(String(200))
    latitude = Column(Float)
    longitude = Column(Float)
    status = Column(String(20), default='active')  # active, inactive, maintenance
    capacity = Column(Integer)
    depth_meters = Column(Float)
    mine_type = Column(String(50))  # underground, surface, open-pit
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    sensors = relationship('Sensor', back_populates='mine', cascade='all, delete-orphan')
    alerts = relationship('Alert', back_populates='mine', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Mine(name='{self.name}', location='{self.location}')>"


class Sensor(Base):
    """Sensor model for monitoring equipment"""
    __tablename__ = 'sensors'

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    mine_id = Column(String(36), ForeignKey('mines.id'), nullable=False)
    sensor_type = Column(String(50), nullable=False)  # temperature, gas, humidity, dust, vibration
    sensor_code = Column(String(20), unique=True, nullable=False)
    zone = Column(String(50))  # A1, B2, C3, etc.
    x_position = Column(Float)  # 3D coordinates
    y_position = Column(Float)
    z_position = Column(Float)
    status = Column(String(20), default='active')  # active, inactive, maintenance, faulty
    threshold_min = Column(Float)
    threshold_max = Column(Float)
    unit = Column(String(20))
    last_reading = Column(Float)
    last_reading_time = Column(DateTime)
    installed_date = Column(DateTime, default=datetime.utcnow)

    # Relationships
    mine = relationship('Mine', back_populates='sensors')
    sensor_data = relationship('SensorData', back_populates='sensor', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Sensor(code='{self.sensor_code}', type='{self.sensor_type}', zone='{self.zone}')>"


class SensorData(Base):
    """Time-series sensor readings"""
    __tablename__ = 'sensor_data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    sensor_id = Column(String(36), ForeignKey('sensors.id'), nullable=False)
    value = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    quality = Column(String(20), default='good')  # good, warning, critical
    is_anomaly = Column(Boolean, default=False)
    predicted_value = Column(Float)  # For predictive analytics

    # Relationships
    sensor = relationship('Sensor', back_populates='sensor_data')

    def __repr__(self):
        return f"<SensorData(sensor_id='{self.sensor_id}', value={self.value}, time='{self.timestamp}')>"


class Alert(Base):
    """Alert model for hazard notifications"""
    __tablename__ = 'alerts'

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    mine_id = Column(String(36), ForeignKey('mines.id'), nullable=False)
    user_id = Column(String(36), ForeignKey('users.id'))
    alert_type = Column(String(50), nullable=False)  # temperature, gas, rockfall, etc.
    severity = Column(String(20), nullable=False)  # low, medium, high, critical
    title = Column(String(200), nullable=False)
    message = Column(Text, nullable=False)
    zone = Column(String(50))
    sensor_id = Column(String(36))
    value = Column(Float)
    threshold = Column(Float)
    status = Column(String(20), default='active')  # active, acknowledged, resolved
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    acknowledged_at = Column(DateTime)
    resolved_at = Column(DateTime)
    acknowledged_by = Column(String(36))
    resolution_notes = Column(Text)

    # Notification tracking
    sms_sent = Column(Boolean, default=False)
    email_sent = Column(Boolean, default=False)
    voice_sent = Column(Boolean, default=False)

    # Relationships
    mine = relationship('Mine', back_populates='alerts')
    user = relationship('User', back_populates='alerts')

    def __repr__(self):
        return f"<Alert(type='{self.alert_type}', severity='{self.severity}', status='{self.status}')>"


class VideoAnalysis(Base):
    """Video/Image analysis results"""
    __tablename__ = 'video_analysis'

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    mine_id = Column(String(36), ForeignKey('mines.id'))
    filename = Column(String(255), nullable=False)
    file_path = Column(String(500))
    file_type = Column(String(20))  # video, image
    analysis_type = Column(String(50))  # rockfall, equipment, personnel
    detection_count = Column(Integer, default=0)
    confidence_score = Column(Float)
    results = Column(JSON)  # Detailed detection results
    status = Column(String(20), default='pending')  # pending, processing, completed, failed
    created_at = Column(DateTime, default=datetime.utcnow)
    processed_at = Column(DateTime)
    processing_time_seconds = Column(Float)

    def __repr__(self):
        return f"<VideoAnalysis(filename='{self.filename}', status='{self.status}')>"


class ActivityLog(Base):
    """User activity logs for audit trail"""
    __tablename__ = 'activity_logs'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(36), ForeignKey('users.id'))
    action = Column(String(100), nullable=False)
    description = Column(Text)
    ip_address = Column(String(50))
    user_agent = Column(String(255))
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)

    # Relationships
    user = relationship('User', back_populates='activity_logs')

    def __repr__(self):
        return f"<ActivityLog(user_id='{self.user_id}', action='{self.action}')>"


class Report(Base):
    """Generated reports"""
    __tablename__ = 'reports'

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    report_type = Column(String(50), nullable=False)  # daily, weekly, monthly, custom
    title = Column(String(200), nullable=False)
    mine_id = Column(String(36), ForeignKey('mines.id'))
    generated_by = Column(String(36), ForeignKey('users.id'))
    file_path = Column(String(500))
    file_format = Column(String(20))  # pdf, excel, csv
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    status = Column(String(20), default='generating')  # generating, completed, failed
    created_at = Column(DateTime, default=datetime.utcnow)
    file_size_kb = Column(Integer)

    def __repr__(self):
        return f"<Report(title='{self.title}', type='{self.report_type}')>"


class PredictionLog(Base):
    """AI prediction logs for predictive analytics"""
    __tablename__ = 'prediction_logs'

    id = Column(Integer, primary_key=True, autoincrement=True)
    sensor_id = Column(String(36), ForeignKey('sensors.id'))
    prediction_type = Column(String(50))  # hazard_forecast, anomaly_detection
    predicted_value = Column(Float)
    actual_value = Column(Float)
    confidence = Column(Float)
    prediction_horizon_hours = Column(Integer)
    predicted_at = Column(DateTime, default=datetime.utcnow)
    actual_at = Column(DateTime)
    accuracy = Column(Float)
    model_version = Column(String(50))

    def __repr__(self):
        return f"<PredictionLog(type='{self.prediction_type}', confidence={self.confidence})>"
