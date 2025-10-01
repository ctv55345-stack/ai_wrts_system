# ============================================================================
# app/models/progress.py - Student Progress Model
# ============================================================================
from app import db
from datetime import datetime

class StudentProgress(db.Model):
    __tablename__ = 'student_progress'
    
    progress_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False, index=True)
    form_id = db.Column(db.Integer, db.ForeignKey('forms.form_id', ondelete='CASCADE'), nullable=False)
    best_score = db.Column(db.Numeric(5, 2), default=0.00)
    average_score = db.Column(db.Numeric(5, 2), default=0.00)
    total_attempts = db.Column(db.Integer, default=0)
    last_practice_date = db.Column(db.DateTime)
    mastery_level = db.Column(db.Enum('learning', 'practicing', 'proficient', 'mastered'), default='learning')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (
        db.UniqueConstraint('student_id', 'form_id', name='unique_student_form'),
    )
    
    def __repr__(self):
        return f'<StudentProgress {self.student_id}-{self.form_id}>'