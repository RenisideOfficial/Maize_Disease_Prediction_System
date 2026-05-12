class TreatmentService:
    """Rule-based treatment recommendations (not AI-generated)"""
    
    TREATMENTS = {
        'Northern Leaf Blight': {
            'chemical': 'Apply fungicides containing Azoxystrobin or Pyraclostrobin',
            'cultural': 'Plant resistant varieties, crop rotation, remove infected leaves',
            'prevention': 'Use disease-free seeds, proper spacing for air circulation'
        },
        'Common Rust': {
            'chemical': 'Apply fungicides with Propiconazole or Mancozeb',
            'cultural': 'Plant resistant hybrids, early planting, remove volunteer corn',
            'prevention': 'Use certified seeds, monitor fields regularly'
        },
        'Gray Leaf Spot': {
            'chemical': 'Apply fungicides containing Azoxystrobin or Fluxapyroxad',
            'cultural': 'Crop rotation, tillage to bury residue, use resistant varieties',
            'prevention': 'Avoid dense planting, ensure good drainage'
        },
        'Healthy': {
            'chemical': 'No treatment needed',
            'cultural': 'Continue good agricultural practices',
            'prevention': 'Regular monitoring, maintain plant health'
        }
    }
    
    @classmethod
    def get_treatment(cls, disease_name):
        """Get treatment recommendation for disease"""
        treatment = cls.TREATMENTS.get(disease_name, cls.TREATMENTS['Healthy'])
        
        return f"""**Chemical Control:** {treatment['chemical']}
**Cultural Control:** {treatment['cultural']}
**Prevention:** {treatment['prevention']}"""