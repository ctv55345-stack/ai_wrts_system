
# ============================================================================
# app/database.py - Database utility functions
# ============================================================================
from app import db
from app.models import *
from sqlalchemy import text

def init_database():
    """Initialize database with tables"""
    db.create_all()
    
def drop_database():
    """Drop all tables"""
    db.drop_all()

def reset_database():
    """Reset database (drop and create)"""
    drop_database()
    init_database()

def execute_stored_procedure(procedure_name, *args):
    """Execute stored procedure"""
    params = ', '.join(['%s'] * len(args))
    sql = f"CALL {procedure_name}({params})"
    return db.session.execute(text(sql), args)

def get_class_current_size(class_id):
    """Get current size of a class"""
    sql = "SELECT GetClassCurrentSize(:class_id)"
    result = db.session.execute(text(sql), {'class_id': class_id})
    return result.scalar()

def update_student_progress(student_id, form_id, new_score):
    """Update student progress using stored procedure"""
    sql = "CALL UpdateStudentProgress(:student_id, :form_id, :new_score)"
    db.session.execute(text(sql), {
        'student_id': student_id,
        'form_id': form_id,
        'new_score': new_score
    })
    db.session.commit()