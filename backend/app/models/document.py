from sqlalchemy import Column, String, DateTime, Integer, Text, JSON, BigInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.db.base import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    filename = Column(String(255), nullable=False, index=True)
    source_type = Column(String(50), nullable=False)  # 'upload', 'crawl'
    source_url = Column(Text, nullable=True)
    file_size = Column(BigInteger, nullable=True)
    upload_date = Column(DateTime, default=datetime.utcnow, index=True)
    doc_metadata = Column(JSON, default=dict)
    status = Column(String(50), default='processing', index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    chunks = relationship("Chunk", back_populates="document", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Document(id={self.id}, filename={self.filename}, status={self.status})>"
