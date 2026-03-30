import uuid

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.models import AffLink

router = APIRouter(prefix="/aff-links", tags=["Link liên kết"])


class AffLinkCreate(BaseModel):
    url: str = Field(min_length=1)
    text_template: str = Field(default="Shop đây nè 👉")


class AffLinkUpdate(BaseModel):
    url: str | None = None
    text_template: str | None = None
    is_active: bool | None = None


def serialize_aff_link(link: AffLink):
    return {
        "id": str(link.id),
        "url": link.url,
        "text_template": link.text_template,
        "is_active": link.is_active,
        "created_at": link.created_at.isoformat() if link.created_at else None,
    }


@router.get("/")
def list_aff_links(db: Session = Depends(get_db)):
    links = db.query(AffLink).order_by(AffLink.created_at.desc()).all()
    return [serialize_aff_link(link) for link in links]


@router.post("/")
def create_aff_link(payload: AffLinkCreate, db: Session = Depends(get_db)):
    link = AffLink(
        url=payload.url.strip(),
        text_template=payload.text_template.strip(),
    )
    db.add(link)
    db.commit()
    db.refresh(link)
    return serialize_aff_link(link)


@router.patch("/{link_id}")
def update_aff_link(link_id: str, payload: AffLinkUpdate, db: Session = Depends(get_db)):
    try:
        link_uuid = uuid.UUID(link_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Mã link không hợp lệ.") from exc

    link = db.query(AffLink).filter(AffLink.id == link_uuid).first()
    if not link:
        raise HTTPException(status_code=404, detail="Không tìm thấy link.")

    if payload.url is not None:
        link.url = payload.url.strip()
    if payload.text_template is not None:
        link.text_template = payload.text_template.strip()
    if payload.is_active is not None:
        link.is_active = payload.is_active

    db.commit()
    db.refresh(link)
    return serialize_aff_link(link)


@router.delete("/{link_id}")
def delete_aff_link(link_id: str, db: Session = Depends(get_db)):
    try:
        link_uuid = uuid.UUID(link_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Mã link không hợp lệ.") from exc

    link = db.query(AffLink).filter(AffLink.id == link_uuid).first()
    if not link:
        raise HTTPException(status_code=404, detail="Không tìm thấy link.")

    db.delete(link)
    db.commit()
    return {"message": "Đã xóa link liên kết."}
