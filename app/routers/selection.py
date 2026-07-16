from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Selection

router = APIRouter(
    prefix="/selection",
    tags=["Selection"]
)


@router.post("/")
def create_selection(
    name: str,
    version: int,
    node_ids: str,
    db: Session = Depends(get_db)
):

    selection = Selection(
        name=name,
        version=version,
        node_ids=node_ids
    )

    db.add(selection)
    db.commit()
    db.refresh(selection)

    return {
        "message": "Selection Created",
        "selection": selection
    }


@router.get("/")
def list_selections(
    db: Session = Depends(get_db)
):

    return db.query(Selection).all()


@router.get("/{selection_id}")
def get_selection(
    selection_id: int,
    db: Session = Depends(get_db)
):

    selection = (
        db.query(Selection)
        .filter(
            Selection.id == selection_id
        )
        .first()
    )

    if not selection:

        return {
            "message": "Selection Not Found"
        }

    return selection