from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


# Stores document information
class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    version = Column(Integer, nullable=False)

    nodes = relationship("Node", back_populates="document")


# Stores every heading/section of the markdown
class Node(Base):
    __tablename__ = "nodes"

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(Integer, ForeignKey("documents.id"))

    parent_id = Column(Integer, ForeignKey("nodes.id"), nullable=True)

    heading = Column(String, nullable=False)

    level = Column(Integer, nullable=False)

    body = Column(Text)

    content_hash = Column(String)

    logical_id = Column(String)

    document = relationship("Document", back_populates="nodes")

    parent = relationship(
        "Node",
        remote_side=[id]
    )


# Stores user selections
class Selection(Base):
    __tablename__ = "selections"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    version = Column(Integer)

    node_ids = Column(Text)


# Stores generated QA test cases
class Generation(Base):
    __tablename__ = "generations"

    id = Column(Integer, primary_key=True, index=True)

    selection_id = Column(
        Integer,
        ForeignKey("selections.id")
    )

    generated_output = Column(Text)

    source_hash = Column(String)