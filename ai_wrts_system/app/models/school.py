# ============================================================================
# app/models/school.py - School Models
# ============================================================================
from app import db
from datetime import datetime, date

class School(db.Model):
    __tablename__ = 'schools'
    
    school_id = db.Column(db.Integer, primary_key=True)
    school_name = db.Column(db.String(200), nullable=False)
    address = db.Column(db.Text)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    status = db.Column(db.Enum('active', 'inactive'), default='active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    classes = db.relationship('Class', backref='school', cascade='all, delete-orphan')
    admin_assignments = db.relationship('SchoolAdminAssignment', backref='school', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<School {self.school_name}>'

class SchoolAdminAssignment(db.Model):
    __tablename__ = 'school_admin_assignments'
    
    assignment_id = db.Column(db.Integer, primary_key=True)
    admin_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False, index=True)
    school_id = db.Column(db.Integer, db.ForeignKey('schools.school_id', ondelete='CASCADE'), nullable=False, index=True)
    role = db.Column(db.Enum('primary_admin', 'backup_admin', 'regional_manager'), default='primary_admin', index=True)
    assigned_date = db.Column(db.Date, default=date.today)
    is_active = db.Column(db.Boolean, default=True)
    
    __table_args__ = (
        db.UniqueConstraint('admin_id', 'school_id', name='unique_admin_school'),
    )
    
    def __repr__(self):
        return f'<SchoolAdminAssignment {self.admin_id}-{self.school_id}>'

