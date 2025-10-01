# ============================================================================
# app/models/evaluation.py - Evaluation Models
# ============================================================================
from app import db
from datetime import datetime

class Evaluation(db.Model):
    __tablename__ = 'evaluations'
    
    evaluation_id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('training_sessions.session_id', ondelete='CASCADE'), nullable=False, index=True)
    evaluation_type = db.Column(db.Enum('ai', 'instructor'), nullable=False, index=True)
    evaluator_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='SET NULL'), index=True)  # NULL for AI
    
    # Common evaluation fields
    overall_score = db.Column(db.Numeric(5, 2), nullable=False, index=True)
    strengths = db.Column(db.Text)
    improvements = db.Column(db.Text)
    feedback = db.Column(db.Text)
    
    # AI-specific fields
    weapon_detected = db.Column(db.String(100))
    weapon_confidence = db.Column(db.Numeric(5, 4))
    
    # Processing info
    processing_time_seconds = db.Column(db.Numeric(8, 3))
    ai_model_version = db.Column(db.String(50))
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    technique_scores = db.relationship('TechniqueScore', backref='evaluation', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Evaluation {self.evaluation_id}>'

class TechniqueScore(db.Model):
    __tablename__ = 'technique_scores'
    
    score_id = db.Column(db.Integer, primary_key=True)
    evaluation_id = db.Column(db.Integer, db.ForeignKey('evaluations.evaluation_id', ondelete='CASCADE'), nullable=False, index=True)
    technique_aspect = db.Column(db.String(50), nullable=False, index=True)  # 'stance', 'movement', 'timing', 'power', 'accuracy'
    score = db.Column(db.Numeric(5, 2), nullable=False, index=True)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<TechniqueScore {self.score_id}>'