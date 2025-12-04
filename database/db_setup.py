
"""
Database Setup Script for MineGuard-3D Enhanced
Creates database, tables, and initial data
"""

import os
import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta
import bcrypt
import random

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database_models import Base, User, Mine, Sensor, Alert, SensorData

# Database configuration
DATABASE_DIR = 'database'
DATABASE_FILE = 'mineguard.db'
DATABASE_PATH = os.path.join(DATABASE_DIR, DATABASE_FILE)
DATABASE_URL = f'sqlite:///{DATABASE_PATH}'

def hash_password(password: str) -> str:
    """Hash password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def create_database():
    """Create database and tables"""
    print("Creating database...")

    # Create database directory if it doesn't exist
    os.makedirs(DATABASE_DIR, exist_ok=True)

    # Create engine
    engine = create_engine(DATABASE_URL, echo=False)

    # Create all tables
    Base.metadata.create_all(engine)

    print(f"✓ Database created at: {DATABASE_PATH}")
    return engine

def create_initial_data(engine):
    """Create initial users, mines, and sensors"""
    print("\nCreating initial data...")

    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        # Check if data already exists
        if session.query(User).count() > 0:
            print("⚠ Database already contains data. Skipping initialization.")
            return

        # Create admin user
        admin = User(
            username='admin',
            email='admin@mineguard3d.com',
            password_hash=hash_password('admin123'),
            full_name='System Administrator',
            role='admin',
            phone='+91-9876543210',
            department='Management'
        )
        session.add(admin)

        # Create test users
        users = [
            User(
                username='user1',
                email='user1@mineguard3d.com',
                password_hash=hash_password('user123'),
                full_name='John Smith',
                role='user',
                phone='+91-9876543211',
                department='Safety'
            ),
            User(
                username='user2',
                email='user2@mineguard3d.com',
                password_hash=hash_password('user123'),
                full_name='Sarah Johnson',
                role='user',
                phone='+91-9876543212',
                department='Operations'
            ),
            User(
                username='engineer1',
                email='engineer1@mineguard3d.com',
                password_hash=hash_password('eng123'),
                full_name='Mike Davis',
                role='user',
                phone='+91-9876543213',
                department='Engineering'
            )
        ]
        session.add_all(users)

        print("✓ Created users (admin, user1, user2, engineer1)")

        # Create mines
        mines = [
            Mine(
                name='Dharwar Gold Mine',
                location='Karnataka, India',
                latitude=15.4589,
                longitude=75.0078,
                status='active',
                capacity=5000,
                depth_meters=850,
                mine_type='underground',
                description='Primary gold extraction site in Karnataka region'
            ),
            Mine(
                name='Singareni Collieries',
                location='Telangana, India',
                latitude=18.0108,
                longitude=79.5865,
                status='active',
                capacity=8000,
                depth_meters=450,
                mine_type='underground',
                description='Major coal mining operation in Telangana'
            ),
            Mine(
                name='Bailadila Iron Ore',
                location='Chhattisgarh, India',
                latitude=18.6298,
                longitude=81.2200,
                status='active',
                capacity=10000,
                depth_meters=200,
                mine_type='open-pit',
                description='Large-scale iron ore mining complex'
            )
        ]
        session.add_all(mines)
        session.commit()

        print(f"✓ Created {len(mines)} mines")

        # Create sensors for each mine
        sensor_types = [
            ('temperature', '°C', 10, 40),
            ('gas_co', 'ppm', 0, 500),
            ('gas_ch4', 'ppm', 0, 1000),
            ('humidity', '%', 30, 80),
            ('dust', 'mg/m³', 0, 150),
            ('vibration', 'mm/s', 0, 20)
        ]

        zones = ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'C1', 'C2']

        sensor_count = 0
        for mine in mines:
            for zone in zones:
                for sensor_type, unit, min_val, max_val in sensor_types:
                    sensor = Sensor(
                        mine_id=mine.id,
                        sensor_type=sensor_type,
                        sensor_code=f"{mine.name[:3].upper()}-{zone}-{sensor_type[:4].upper()}-{random.randint(100,999)}",
                        zone=zone,
                        x_position=random.uniform(-100, 100),
                        y_position=random.uniform(-100, 100),
                        z_position=random.uniform(-50, 0),
                        status='active',
                        threshold_min=min_val,
                        threshold_max=max_val,
                        unit=unit,
                        last_reading=random.uniform(min_val, max_val),
                        last_reading_time=datetime.utcnow()
                    )
                    session.add(sensor)
                    sensor_count += 1

        session.commit()
        print(f"✓ Created {sensor_count} sensors across all mines")

        # Create sample sensor data (last 24 hours)
        print("\nGenerating sample sensor data...")
        sensors = session.query(Sensor).all()
        data_count = 0

        for sensor in sensors[:20]:  # Limit to first 20 sensors for speed
            for hour in range(24):
                timestamp = datetime.utcnow() - timedelta(hours=23-hour)
                base_value = (sensor.threshold_min + sensor.threshold_max) / 2
                value = base_value + random.uniform(-5, 5)

                # Add some anomalies
                is_anomaly = random.random() < 0.05
                if is_anomaly:
                    value = random.uniform(sensor.threshold_max * 0.9, sensor.threshold_max * 1.1)

                sensor_data = SensorData(
                    sensor_id=sensor.id,
                    value=value,
                    timestamp=timestamp,
                    quality='critical' if is_anomaly else 'good',
                    is_anomaly=is_anomaly
                )
                session.add(sensor_data)
                data_count += 1

        session.commit()
        print(f"✓ Generated {data_count} sample sensor readings")

        # Create sample alerts
        print("\nCreating sample alerts...")
        alert_types = ['temperature', 'gas_co', 'dust', 'vibration']
        severities = ['medium', 'high', 'critical']

        for i in range(5):
            alert_type = random.choice(alert_types)
            severity = random.choice(severities)
            mine = random.choice(mines)

            alert = Alert(
                mine_id=mine.id,
                user_id=admin.id,
                alert_type=alert_type,
                severity=severity,
                title=f"{alert_type.upper()} Alert in {mine.name}",
                message=f"Hazardous {alert_type} levels detected. Immediate action required.",
                zone=random.choice(zones),
                status='active' if i < 3 else 'resolved',
                created_at=datetime.utcnow() - timedelta(hours=random.randint(1, 48))
            )
            session.add(alert)

        session.commit()
        print("✓ Created 5 sample alerts")

        print("\n" + "="*50)
        print("✅ Database initialization complete!")
        print("="*50)
        print("\n🔑 Default Login Credentials:")
        print("   Admin: admin / admin123")
        print("   User:  user1 / user123")
        print("="*50)

    except Exception as e:
        session.rollback()
        print(f"❌ Error creating initial data: {e}")
        raise
    finally:
        session.close()

def main():
    """Main setup function"""
    print("="*50)
    print("  MineGuard-3D Database Setup")
    print("="*50)

    try:
        engine = create_database()
        create_initial_data(engine)
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
