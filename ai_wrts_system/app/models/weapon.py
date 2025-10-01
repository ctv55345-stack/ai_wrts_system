# ============================================================================
# app/models/weapon.py - Weapon Models
# ============================================================================
from app import db
from datetime import datetime, date

class Weapon(db.Model):
    __tablename__ = 'weapons'
    
    weapon_id = db.Column(db.Integer, primary_key=True)
    weapon_name = db.Column(db.String(100), nullable=False)
    weapon_type = db.Column(db.Enum('kiếm', 'thương', 'gậy', 'đại_đao'), nullable=False)
    description = db.Column(db.Text)
    difficulty_level = db.Column(db.Enum('beginner', 'intermediate', 'advanced'), default='beginner')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    forms = db.relationship('Form', backref='weapon', cascade='all, delete-orphan')
    specializations = db.relationship('InstructorSpecialization', backref='weapon', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Weapon {self.weapon_name}>'

class InstructorSpecialization(db.Model):
    __tablename__ = 'instructor_specializations'
    
    instructor_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), primary_key=True, index=True)
    weapon_id = db.Column(db.Integer, db.ForeignKey('weapons.weapon_id', ondelete='CASCADE'), primary_key=True, index=True)
    proficiency_level = db.Column(db.Enum('basic', 'intermediate', 'advanced', 'expert', 'master'), default='advanced', index=True)
    years_teaching = db.Column(db.Integer, default=0)
    certification_date = db.Column(db.Date)
    notes = db.Column(db.Text)
    
    def __repr__(self):
        return f'<InstructorSpecialization {self.instructor_id}-{self.weapon_id}>'