# ============================================================================
# app/models/activity.py - Activity Log Model
# ============================================================================
from app import db
from datetime import datetime
from sqlalchemy.dialects.mysql import JSON

class ActivityLog(db.Model):
    __tablename__ = 'activity_logs'
    
    log_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='SET NULL'), index=True)
    action = db.Column(db.String(100), nullable=False)
    target_table = db.Column(db.String(50))
    target_id = db.Column(db.Integer)
    old_values = db.Column(JSON)
    new_values = db.Column(JSON)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    __table_args__ = (
        db.Index('idx_user_action', 'user_id', 'action'),
        db.Index('idx_target', 'target_table', 'target_id'),
    )
    
    def __repr__(self):
        return f'<ActivityLog {self.log_id}>'