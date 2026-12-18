"""Initialize the local training schedule with stable identifiers."""

from datetime import UTC, datetime, timedelta
from os import urandom
from uuid import NAMESPACE_URL, uuid5

from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from sqlalchemy import select

from app.db.session import session_factory
from app.models.foundation import CourseSession, Enrollment, User


def demo_user(db, role, email, name, password, *, existing_only=False):
    key = uuid5(NAMESPACE_URL, "attendance-demo/" + email)
    existing = db.scalar(select(User).where(User.email == email))
    if existing:
        if existing.id != key or existing.role != role:
            raise RuntimeError("Compte préexistant hors démonstration. Import annulé.")
        return existing
    if existing_only:
        raise SystemExit("Initialisez les comptes avec python -m app.demo avant --next-week.")
    hasher = Argon2id(salt=urandom(16), length=32, iterations=3, lanes=1, memory_cost=65536)
    user = User(
        id=key,
        email=email,
        role=role,
        first_name=name,
        last_name="Démo",
        password_hash=hasher.derive_phc_encoded(password.encode()),
    )
    db.add(user)
    db.flush()
    return user


def seed(db, *, next_week=False):
    trainer = demo_user(
        db, "trainer", "formateur@example.com", "Camille", "Formateur123", existing_only=next_week
    )
    student = demo_user(
        db, "student", "etudiant@example.com", "Alex", "Etudiant123", existing_only=next_week
    )
    today = datetime.now(UTC)
    monday = (today - timedelta(days=today.weekday())).replace(
        hour=9, minute=0, second=0, microsecond=0
    )
    if next_week:
        monday += timedelta(days=7)
    subjects = [
        "Développement Web",
        "Bases de données",
        "Gestion de projet",
        "Anglais",
        "Atelier Python",
    ]
    for day, title in enumerate(subjects):
        slot = f"{monday.date()}/{day}" if next_week else str(day)
        key = uuid5(NAMESPACE_URL, f"attendance-demo/course/{slot}")
        start = monday + timedelta(days=day)
        course = db.get(CourseSession, key)
        if course is None:
            db.add(
                CourseSession(
                    id=key,
                    title=title,
                    trainer_id=trainer.id,
                    starts_at=start,
                    ends_at=start + timedelta(minutes=90),
                    mode="on_site",
                    location=f"Salle B20{day + 1}",
                )
            )
            db.flush()
        elif course.trainer_id != trainer.id:
            raise RuntimeError("Séance préexistante hors démonstration. Import annulé.")
        if db.get(Enrollment, (key, student.id)) is None:
            db.add(Enrollment(session_id=key, student_id=student.id))


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser()
    parser.add_argument("--next-week", action="store_true", help="Préparer la semaine prochaine")
    args = parser.parse_args()
    with session_factory().begin() as db:
        seed(db, next_week=args.next_week)
