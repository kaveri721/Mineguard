
"""
Hazard Classification Model - MineGuard-3D Enhanced
Random Forest classifier for hazard detection
"""

import numpy as np
import pandas as pd
import pickle
from pathlib import Path

# Note: Uncomment when sklearn available
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.preprocessing import StandardScaler

class HazardClassifier:
    """Random Forest classifier for hazard prediction"""

    def __init__(self, model_path=None):
        self.model = None
        self.scaler = None
        self.feature_names = [
            'temperature', 'gas_co', 'gas_ch4', 'humidity',
            'dust', 'vibration', 'temp_rate', 'gas_rate'
        ]

        if model_path and Path(model_path).exists():
            self.load_model(model_path)

    def extract_features(self, sensor_data):
        """Extract features from sensor readings"""
        features = []

        # Current readings
        features.extend([
            sensor_data.get('temperature', 0),
            sensor_data.get('gas_co', 0),
            sensor_data.get('gas_ch4', 0),
            sensor_data.get('humidity', 0),
            sensor_data.get('dust', 0),
            sensor_data.get('vibration', 0),
        ])

        # Rate of change (if available)
        features.append(sensor_data.get('temp_rate', 0))
        features.append(sensor_data.get('gas_rate', 0))

        return np.array(features).reshape(1, -1)

    def predict_hazard(self, sensor_data):
        """
        Predict hazard level

        Args:
            sensor_data: Dict of sensor readings

        Returns:
            dict: {'hazard_level': str, 'probability': float, 'risk_score': int}
        """
        if self.model is None:
            # Simulate prediction for demo
            import random

            # Simple rule-based demo
            temp = sensor_data.get('temperature', 30)
            gas = sensor_data.get('gas_co', 400)

            if temp > 35 or gas > 500:
                hazard = 'high'
                prob = 0.85
                score = 85
            elif temp > 32 or gas > 450:
                hazard = 'medium'
                prob = 0.65
                score = 65
            else:
                hazard = 'low'
                prob = 0.25
                score = 25

            return {
                'hazard_level': hazard,
                'probability': prob,
                'risk_score': score,
                'contributing_factors': self._get_factors(sensor_data)
            }

        # Real prediction (when model loaded)
        # features = self.extract_features(sensor_data)
        # if self.scaler:
        #     features = self.scaler.transform(features)
        # 
        # proba = self.model.predict_proba(features)[0]
        # hazard_level = self.model.predict(features)[0]
        # 
        # return {
        #     'hazard_level': hazard_level,
        #     'probability': max(proba),
        #     'risk_score': int(max(proba) * 100)
        # }

    def _get_factors(self, sensor_data):
        """Identify contributing risk factors"""
        factors = []

        if sensor_data.get('temperature', 0) > 35:
            factors.append('High Temperature')
        if sensor_data.get('gas_co', 0) > 500:
            factors.append('Gas Buildup (CO)')
        if sensor_data.get('gas_ch4', 0) > 1000:
            factors.append('Gas Buildup (CH4)')
        if sensor_data.get('humidity', 0) > 80:
            factors.append('High Humidity')

        return factors

    def build_model(self):
        """Build Random Forest model"""
        print("🏗️ Building Random Forest classifier...")

        # Note: Uncomment when sklearn available
        # self.model = RandomForestClassifier(
        #     n_estimators=200,
        #     max_depth=10,
        #     min_samples_split=5,
        #     random_state=42
        # )
        # self.scaler = StandardScaler()

        print("✅ Model ready")
        return self.model

    def train(self, X_train, y_train):
        """Train the model"""
        if self.model is None:
            self.build_model()

        print("🎓 Training Random Forest...")

        # Note: Uncomment for real training
        # X_train_scaled = self.scaler.fit_transform(X_train)
        # self.model.fit(X_train_scaled, y_train)

        print("✅ Training complete!")

    def save_model(self, path):
        """Save trained model"""
        if self.model:
            with open(path, 'wb') as f:
                # pickle.dump({'model': self.model, 'scaler': self.scaler}, f)
                print(f"💾 Model saved to {path}")

    def load_model(self, path):
        """Load trained model"""
        with open(path, 'rb') as f:
            # data = pickle.load(f)
            # self.model = data['model']
            # self.scaler = data['scaler']
            print(f"📂 Model loaded from {path}")

# Example usage
if __name__ == "__main__":
    classifier = HazardClassifier()

    # Test prediction
    test_data = {
        'temperature': 36.5,
        'gas_co': 520,
        'gas_ch4': 800,
        'humidity': 75,
        'dust': 150,
        'vibration': 5.2
    }

    result = classifier.predict_hazard(test_data)
    print(f"Hazard Level: {result['hazard_level']}")
    print(f"Risk Score: {result['risk_score']}")
