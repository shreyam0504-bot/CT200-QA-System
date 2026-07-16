import json
import hashlib

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Selection, Node, Generation
from app.llm import generate_test_cases

router = APIRouter(
    prefix="/generation",
    tags=["Generation"]
)


@router.post("/{selection_id}")
def generate_test_cases_api(
    selection_id: int,
    db: Session = Depends(get_db)
):

    selection = (
        db.query(Selection)
        .filter(Selection.id == selection_id)
        .first()
    )

    if not selection:
        raise HTTPException(
            status_code=404,
            detail="Selection not found"
        )

    try:
        node_ids = [
            int(i.strip())
            for i in selection.node_ids.split(",")
            if i.strip()
        ]
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid node IDs in selection."
        )

    nodes = (
        db.query(Node)
        .filter(Node.id.in_(node_ids))
        .all()
    )

    if not nodes:
        raise HTTPException(
            status_code=404,
            detail="Selected nodes not found."
        )

    section_title = " | ".join(
        node.heading
        for node in nodes
    )

    section_body = "\n\n".join(
        node.body
        for node in nodes
    )

    generated = generate_test_cases(
        section_title,
        section_body
    )

    if "error" in generated:
        raise HTTPException(
            status_code=500,
            detail=generated["error"]
        )

    combined_hash = hashlib.sha256(
        "".join(
            node.content_hash
            for node in nodes
        ).encode("utf-8")
    ).hexdigest()

    generation = Generation(
        selection_id=selection.id,
        generated_output=json.dumps(
            generated,
            indent=4
        ),
        source_hash=combined_hash
    )

    db.add(generation)
    db.commit()
    db.refresh(generation)

    return {
        "message": "Test cases generated successfully.",
        "generation_id": generation.id,
        "selection_id": selection.id,
        "test_cases": generated
    }


@router.get("/")
def list_generations(
    db: Session = Depends(get_db)
):

    return db.query(Generation).all()


@router.get("/{generation_id}")
def get_generation(
    generation_id: int,
    db: Session = Depends(get_db)
):

    generation = (
        db.query(Generation)
        .filter(
            Generation.id == generation_id
        )
        .first()
    )

    if not generation:
        raise HTTPException(
            status_code=404,
            detail="Generation not found"
        )

    return {
        "id": generation.id,
        "selection_id": generation.selection_id,
        "source_hash": generation.source_hash,
        "generated_output": json.loads(
            generation.generated_output
        )
    }