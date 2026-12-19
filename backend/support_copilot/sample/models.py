from datetime import UTC, datetime

from sqlalchemy import DateTime
from sqlmodel import Field, SQLModel


class SampleItemBase(SQLModel):
    source_id: int = Field(unique=True, index=True)
    title: str = Field(max_length=255)
    body: str


class SampleItemCreate(SampleItemBase):
    pass


class SampleItem(SampleItemBase, table=True):
    __tablename__ = "sample_items"

    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_type=DateTime(timezone=True),
    )
