# ============================================================================
# app/models/training.py - Training Session Model
# ============================================================================
from app import db
from datetime import datetime

class TrainingSession(db.Model):
    __tablename__ = 'training_sessions'
    
    session_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False, index=True)
    form_id = db.Column(db.Integer, db.ForeignKey('forms.form_id', ondelete='CASCADE'), nullable=False, index=True)
    class_id = db.Column(db.Integer, db.ForeignKey('classes.class_id', ondelete='SET NULL'))
    video_file_id = db.Column(db.Integer, db.ForeignKey('media_files.file_id', ondelete='CASCADE'), nullable=False, index=True)
    processing_status = db.Column(db.Enum('uploaded', 'processing', 'completed', 'failed'), default='uploaded')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    evaluations = db.relationship('Evaluation', backref='session', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<TrainingSession {self.session_id}>'