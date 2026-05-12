from app.schemas.prediction import Prediction
from app.schemas import db
import os
from werkzeug.utils import secure_filename
from app.services.model_service import ModelService
from app.services.treatment_service import TreatmentService

class PredictionHandler:
    
    @staticmethod
    def process_prediction(current_user, file, app_config):
        if not file:
            return {'error': 'No file provided'}, 400
        
        extension = file.filename.rsplit('.', 1)[1].lower()
        if extension not in app_config['ALLOWED_EXTENSIONS']:
            return {'error': 'File type not allowed'}, 400
        
        filename = secure_filename(f"{current_user.id}_{file.filename}")
        filepath = os.path.join(app_config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            model_service = ModelService()
            disease_name, confidence = model_service.predict(filepath)
            treatment = TreatmentService.get_treatment(disease_name)
            
            prediction = Prediction(
                user_id=current_user.id,
                image_path=filepath,
                disease_name=disease_name,
                confidence_score=confidence,
                treatment_recommendation=treatment
            )
            db.session.add(prediction)
            db.session.commit()
            
            return {
                'disease_name': disease_name,
                'confidence_score': confidence,
                'treatment_recommendation': treatment,
                'prediction_id': prediction.id
            }, 200
            
        except Exception as e:
            if os.path.exists(filepath):
                os.remove(filepath)
            return {'error': f'Prediction failed: {str(e)}'}, 500
    
    @staticmethod
    def get_user_history(current_user):
        predictions = Prediction.query.filter_by(user_id=current_user.id)\
                                       .order_by(Prediction.prediction_date.desc())\
                                       .all()
        
        return {'history': [p.to_dict() for p in predictions]}, 200