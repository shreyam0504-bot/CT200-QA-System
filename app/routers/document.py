from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.parser import parse_markdown
from app.crud import (
    create_document,
    save_nodes,
    get_documents,
    get_nodes,
    get_node_by_id,
    get_children,
    search_nodes
)

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/parse")
def parse_document(db: Session = Depends(get_db)):

    nodes = parse_markdown("data/ct200_manual.md")

    document = create_document(
        db=db,
        name="CT200",
        version=1
    )

    save_nodes(
        db=db,
        document_id=document.id,
        nodes=nodes
    )

    return {
        "message": "Document Parsed Successfully",
        "document_id": document.id,
        "nodes_parsed": len(nodes)
    }


@router.get("/")
def list_documents(
    db: Session = Depends(get_db)
):

    return get_documents(db)


@router.get("/nodes")
def list_nodes(
    db: Session = Depends(get_db)
):

    return get_nodes(db)


@router.get("/node/{node_id}")
def get_node(
    node_id: int,
    db: Session = Depends(get_db)
):

    node = get_node_by_id(
        db,
        node_id
    )

    if not node:
        return {
            "message": "Node not found"
        }

    children = get_children(
        db,
        node.id
    )

    return {
        "node": node,
        "children": children
    }


@router.get("/search")
def search(
    keyword: str,
    db: Session = Depends(get_db)
):

    return search_nodes(
        db,
        keyword
    )