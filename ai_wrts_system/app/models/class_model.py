# ============================================================================
# app/models/class_model.py - Class Models
# ============================================================================
from app import db
from datetime import datetime

class Class(db.Model):
    __tablename__ = 'classes'
    
    class_id = db.Column(db.Integer, primary_key=True)
    class_name = db.Column(db.String(200), nullable=False)
    school_id = db.Column(db.Integer, db.ForeignKey('schools.school_id', ondelete='CASCADE'), nullable=False)
    instructor_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False, index=True)
    max_students = db.Column(db.Integer, default=20)
    skill_level = db.Column(db.Enum('beginner', 'intermediate', 'advanced'), default='beginner')
    description = db.Column(db.Text)
    room = db.Column(db.String(100))
    status = db.Column(db.Enum('active', 'inactive'), default='active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    schedules = db.relationship('ClassSchedule', backref='class_obj', cascade='all, delete-orphan')
    student_enrollments = db.relationship('StudentClass', backref='class_obj', cascade='all, delete-orphan')
    training_sessions = db.relationship('TrainingSession', backref='class_obj')
    
    __table_args__ = (
        db.UniqueConstraint('class_name', 'school_id', name='unique_class_name_school'),
    )
    
    def get_current_size(self):
        return StudentClass.query.filter_by(class_id=self.class_id, status='active').count()
    
    def __repr__(self):
        return f'<Class {self.class_name}>'

class ClassSchedule(db.Model):
    __tablename__ = 'class_schedules'
    
    schedule_id = db.Column(db.Integer, primary_key=True)
    class_id = db.Column(db.Integer, db.ForeignKey('classes.class_id', ondelete='CASCADE'), nullable=False, index=True)
    day_of_week = db.Column(db.SmallInteger, nullable=False)  # 1=Monday, 2=Tuesday, ..., 7=Sunday
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        db.Index('idx_class_day', 'class_id', 'day_of_week'),
        db.Index('idx_time_range', 'start_time', 'end_time'),
    )
    
    def __repr__(self):
        return f'<ClassSchedule {self.class_id}-{self.day_of_week}>'

class StudentClass(db.Model):
    __tablename__ = 'student_classes'
    
    student_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), primary_key=True)
    class_id = db.Column(db.Integer, db.ForeignKey('classes.class_id', ondelete='CASCADE'), primary_key=True)
    enrollment_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.Enum('active', 'completed', 'dropped'), default='active')
    
    def __repr__(self):
        return f'<StudentClass {self.student_id}-{self.class_id}>'