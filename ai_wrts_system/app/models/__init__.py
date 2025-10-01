# ============================================================================
# app/models/__init__.py - Import all models
# ============================================================================
from app.models.user import User, StudentProfile, InstructorProfile, SchoolAdminProfile
from app.models.school import School, SchoolAdminAssignment
from app.models.weapon import Weapon, InstructorSpecialization
from app.models.media import MediaFile
from app.models.form import Form
from app.models.class_model import Class, ClassSchedule, StudentClass
from app.models.training import TrainingSession
from app.models.evaluation import Evaluation, TechniqueScore
from app.models.progress import StudentProgress
from app.models.activity import ActivityLog
