from pydantic import BaseModel
from typing import List, Optional


# ----------------------------
# Document Schemas
# ----------------------------

class DocumentCreate(BaseModel):
    name: str
    version: int


class DocumentResponse(BaseModel):
    id: int
    name: str
    version: int

    class Config:
        from_attributes = True


# ----------------------------
# Node Schemas
# ----------------------------

class NodeResponse(BaseModel):
    id: int
    heading: str
    level: int
    body: str
    content_hash: str
    parent_id: Optional[int]

    class Config:
        from_attributes = True


# ----------------------------
# Selection Schemas
# ----------------------------

class SelectionCreate(BaseModel):
    name: str
    node_ids: List[int]
    version: int


class SelectionResponse(BaseModel):
    id: int
    name: str
    node_ids: str
    version: int

    class Config:
        from_attributes = True


# ----------------------------
# Generation Schemas
# ----------------------------

class GenerationResponse(BaseModel):
    id: int
    selection_id: int
    generated_output: str
    source_hash: str

    class Config:
        from_attributes = True