from sqlalchemy.orm import Session

from app.models import Activity

DEFAULT_ACTIVITIES = [
    ("Spacer", "tree", "Spokojny spacer po okolicy"),
    ("Bieganie", "lightning-charge", "Trening biegowy na zewnątrz"),
    ("Rower", "bicycle", "Przejażdżka rowerowa")
]


def seed_activities(db: Session) -> None:
    if db.query(Activity).count() > 0:
        return
    db.add_all(Activity(name=n, icon=i, description=d) for n, i, d in DEFAULT_ACTIVITIES)
    db.commit()
