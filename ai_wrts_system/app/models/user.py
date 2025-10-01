from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False, index=True)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20))
    role = db.Column(db.Enum('student', 'instructor', 'admin', 'school_admin'), nullable=False, index=True)
    status = db.Column(db.Enum('active', 'inactive'), default='active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    student_profile = db.relationship('StudentProfile', backref='user', uselist=False, cascade='all, delete-orphan')
    instructor_profile = db.relationship('InstructorProfile', backref='user', uselist=False, cascade='all, delete-orphan')
    school_admin_profile = db.relationship('SchoolAdminProfile', backref='user', uselist=False, cascade='all, delete-orphan')
    
    # Training relationships
    training_sessions = db.relationship('TrainingSession', backref='student', cascade='all, delete-orphan')
    evaluations = db.relationship('Evaluation', foreign_keys='Evaluation.evaluator_id', backref='evaluator')
    student_progress = db.relationship('StudentProgress', backref='student', cascade='all, delete-orphan')
    
    # Class relationships
    student_classes = db.relationship('StudentClass', backref='student', cascade='all, delete-orphan')
    instructor_classes = db.relationship('Class', backref='instructor')
    
    # Media files uploaded
    uploaded_files = db.relationship('MediaFile', backref='uploader')
    
    # Activity logs
    activity_logs = db.relationship('ActivityLog', backref='user')
    
    def get_id(self):
        return str(self.user_id)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_student(self):
        return self.role == 'student'
    
    def is_instructor(self):
        return self.role == 'instructor'
    
    def is_admin(self):
        return self.role in ['admin', 'school_admin']
    
    def __repr__(self):
        return f'<User {self.username}>'

class StudentProfile(db.Model):
    __tablename__ = 'student_profiles'
    
    student_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), primary_key=True)
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.Enum('male', 'female', 'other'))
    parent_contact = db.Column(db.String(100))
    parent_phone = db.Column(db.String(20))
    rank_level = db.Column(db.Enum('beginner', 'intermediate', 'advanced', 'proficient', 'expert'), default='beginner')
    skill_level = db.Column(db.Enum('beginner', 'intermediate', 'advanced'), default='beginner')
    joined_date = db.Column(db.Date, default=date.today)
    
    def __repr__(self):
        return f'<StudentProfile {self.student_id}>'

class InstructorProfile(db.Model):
    __tablename__ = 'instructor_profiles'
    
    instructor_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), primary_key=True)
    hire_date = db.Column(db.Date, default=date.today)
    experience_years = db.Column(db.Integer, default=0)
    rank_level = db.Column(db.Enum('beginner', 'intermediate', 'advanced', 'expert', 'master'), default='advanced')
    bio = db.Column(db.Text)
    
    # Specializations relationship
    specializations = db.relationship('InstructorSpecialization', backref='instructor', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<InstructorProfile {self.instructor_id}>'

class SchoolAdminProfile(db.Model):
    __tablename__ = 'school_admin_profiles'
    
    admin_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), primary_key=True)
    hire_date = db.Column(db.Date, default=date.today)
    position = db.Column(db.Enum('manager', 'director', 'owner', 'assistant_manager'), default='manager')
    management_level = db.Column(db.Enum('branch', 'regional', 'corporate'), default='branch')
    
    # School assignments relationship
    school_assignments = db.relationship('SchoolAdminAssignment', backref='admin', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<SchoolAdminProfile {self.admin_id}>'