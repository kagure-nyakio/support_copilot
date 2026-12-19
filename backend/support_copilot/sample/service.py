from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, select

from support_copilot.sample.models import SampleItem, SampleItemCreate


def create_item(*, session: Session, item_in: SampleItemCreate) -> SampleItem:
    item = SampleItem.model_validate(item_in)

    session.add(item)

    session.commit()

    session.refresh(item)
    return item


def upsert_sample_item(*, session: Session, item_in: SampleItemCreate) -> None:
    payload = item_in.model_dump()
    query = (
        insert(SampleItem)
        .values(**payload)
        .on_conflict_do_nothing(index_elements=["source_id"])
    )
    session.exec(query)
    session.commit()


def get_item(*, session: Session, source_id: int) -> SampleItem | None:
    item = select(SampleItem).where(SampleItem.source_id == source_id)

    return session.exec(item).first()
