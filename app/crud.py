from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models import Document, Node


def create_document(db: Session, name: str, version: int):

    document = Document(
        name=name,
        version=version
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return document


def save_nodes(db: Session, document_id: int, nodes):

    for node in nodes:

        db_node = Node(
            document_id=document_id,
            parent_id=node["parent_id"],
            heading=node["heading"],
            level=node["level"],
            body=node["body"],
            content_hash=node["content_hash"],
            logical_id=node["heading"]
        )

        db.add(db_node)

    db.commit()


def get_documents(db: Session):

    return db.query(Document).all()


def get_nodes(db: Session):

    return db.query(Node).all()


def get_node_by_id(db: Session, node_id: int):

    return (
        db.query(Node)
        .filter(Node.id == node_id)
        .first()
    )


def get_children(db: Session, parent_id: int):

    return (
        db.query(Node)
        .filter(Node.parent_id == parent_id)
        .all()
    )


def search_nodes(db: Session, keyword: str):

    return (
        db.query(Node)
        .filter(
            or_(
                Node.heading.ilike(f"%{keyword}%"),
                Node.body.ilike(f"%{keyword}%")
            )
        )
        .all()
    )