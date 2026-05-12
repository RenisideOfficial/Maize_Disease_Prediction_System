from flask import Blueprint, request, jsonify, current_app
from app.middleware.auth_middleware import token_required
from app.handlers.prediction_handler import PredictionHandler

prediction_bp = Blueprint('prediction', __name__, url_prefix='/api')

@prediction_bp.route('/predict', methods=['POST'])
@token_required
def predict(current_user):
    """Make disease prediction"""
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400
    
    file = request.files['image']
    
    app_config = {
        'UPLOAD_FOLDER': current_app.config['UPLOAD_FOLDER'],
        'ALLOWED_EXTENSIONS': current_app.config['ALLOWED_EXTENSIONS']
    }
    
    response, status_code = PredictionHandler.process_prediction(current_user, file, app_config)
    return jsonify(response), status_code

@prediction_bp.route('/history', methods=['GET'])
@token_required
def get_history(current_user):
    """Get user's prediction history"""
    response, status_code = PredictionHandler.get_user_history(current_user)
    return jsonify(response), status_code