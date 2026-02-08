from sqlalchemy import Column, String, DateTime, Integer, Text, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.db.base import Base

class Query(Base):
    __tablename__ = "queries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    query_text = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    user_id = Column(String(255), nullable=True, index=True)
    session_id = Column(String(255), nullable=True, index=True)

    # Relationships
    result = relationship("QueryResult", back_populates="query", uselist=False)

    def __repr__(self):
        return f"<Query(id={self.id}, text={self.query_text[:50]}...)>"

class QueryResult(Base):
    __tablename__ = "query_results"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    query_id = Column(UUID(as_uuid=True), ForeignKey('queries.id', ondelete='CASCADE'), nullable=False, unique=True)
    answer = Column(Text, nullable=False)
    sources = Column(JSON, default=list)  # List of source citations
    latency_ms = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    query = relationship("Query", back_populates="result")

    def __repr__(self):
        return f"<QueryResult(id={self.id}, query_id={self.query_id})>"
