# ============================================================================
# app/models/media.py - Media File Model
# ============================================================================
from app import db
from datetime import datetime
from sqlalchemy.dialects.mysql import JSON

class MediaFile(db.Model):
    __tablename__ = 'media_files'
    
    file_id = db.Column(db.Integer, primary_key=True)
    file_name = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_type = db.Column(db.Enum('video', 'image', 'audio', 'document'), nullable=False, index=True)
    file_format = db.Column(db.String(10))  # 'mp4', 'avi', 'jpg', etc.
    file_size_bytes = db.Column(db.BigInteger)
    duration_seconds = db.Column(db.Numeric(8, 2))  # for video/audio
    resolution = db.Column(db.String(20))  # '1920x1080'
    fps = db.Column(db.Integer)  # frames per second for video
    upload_date = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='SET NULL'), index=True)
    file_status = db.Column(db.Enum('uploading', 'available', 'processing', 'corrupted', 'deleted'), default='uploading', index=True)
    storage_location = db.Column(db.Enum('local', 'cloud', 'cdn'), default='local')
    file_hash = db.Column(db.String(64))  # for integrity checking
    file_metadata = db.Column(JSON)  # additional file metadata
    
    # Relationships
    forms_as_standard = db.relationship('Form', foreign_keys='Form.standard_video_file_id', backref='standard_video')
    forms_as_thumbnail = db.relationship('Form', foreign_keys='Form.thumbnail_file_id', backref='thumbnail')
    training_sessions = db.relationship('TrainingSession', backref='video_file')
    
    def __repr__(self):
        return f'<MediaFile {self.file_name}>'