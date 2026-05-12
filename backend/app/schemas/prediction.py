from app.schemas import db
from datetime import datetime

class Prediction(db.Model):
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    image_path = db.Column(db.String(500))
    disease_name = db.Column(db.String(100), nullable=False)
    confidence_score = db.Column(db.Float, nullable=False)
    treatment_recommendation = db.Column(db.Text)
    prediction_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'disease_name': self.disease_name,
            'confidence_score': self.confidence_score,
            'treatment_recommendation': self.treatment_recommendation,
            'prediction_date': self.prediction_date.isoformat() if self.prediction_date else None,
            'image_path': self.image_path
        }