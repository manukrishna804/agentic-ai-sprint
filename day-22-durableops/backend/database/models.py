from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class Workflow(Base):

    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(255), nullable=False)

    description = Column(Text)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )


class Execution(Base):

    __tablename__ = "executions"

    id = Column(Integer, primary_key=True, index=True)

    workflow_id = Column(
        Integer,
        ForeignKey("workflows.id"),
        nullable=False
    )

    status = Column(
        String(50),
        default="pending"
    )

    current_step = Column(Integer, default=0)

    total_steps = Column(Integer, default=0)

    started_at = Column(DateTime)

    completed_at = Column(DateTime)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )


class OperationLog(Base):

    __tablename__ = "operation_logs"

    id = Column(Integer, primary_key=True, index=True)

    execution_id = Column(
        Integer,
        ForeignKey("executions.id"),
        nullable=False
    )

    operation_id = Column(
        String(100),
        nullable=False,
        unique=True
    )

    operation_name = Column(String(255))

    status = Column(
        String(50),
        default="pending"
    )

    attempts = Column(Integer, default=0)

    result = Column(Text)

    error = Column(Text)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        onupdate=func.now()
    )