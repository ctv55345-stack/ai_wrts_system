# ============================================================================
# app/models/form.py - Form Model
# ============================================================================
from app import db
from datetime import datetime

class Form(db.Model):
    __tablename__ = 'forms'
    
    form_id = db.Column(db.Integer, primary_key=True)
    form_name = db.Column(db.String(200), nullable=False)
    weapon_id = db.Column(db.Integer, db.ForeignKey('weapons.weapon_id', ondelete='CASCADE'), nullable=False)
    difficulty_level = db.Column(db.Enum('beginner', 'intermediate', 'advanced'), default='beginner')
    description = db.Column(db.Text)
    instructions = db.Column(db.Text)
    standard_video_file_id = db.Column(db.Integer, db.ForeignKey('media_files.file_id', ondelete='SET NULL'))
    thumbnail_file_id = db.Column(db.Integer, db.ForeignKey('media_files.file_id', ondelete='SET NULL'))
    created_by = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False)
    status = db.Column(db.Enum('draft', 'active', 'inactive', 'archived'), default='draft')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    training_sessions = db.relationship('TrainingSession', backref='form', cascade='all, delete-orphan')
    student_progress = db.relationship('StudentProgress', backref='form', cascade='all, delete-orphan')
    
    __table_args__ = (
        db.UniqueConstraint('form_name', 'weapon_id', name='unique_form_name_weapon'),
    )
    
    def __repr__(self):
        return f'<Form {self.form_name}>'
