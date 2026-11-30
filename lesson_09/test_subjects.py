import uuid

from sqlalchemy.orm import Session

from models import Subject


def unique_title():
    return f"autotest-{uuid.uuid4().hex[:8]}"


def get_subject(engine, subject_id):
    """Читает запись новой сессией, чтобы видеть данные из базы."""
    with Session(engine) as check_session:
        return check_session.get(Subject, subject_id)


def test_add_subject(engine, session, subject_id):
    title = unique_title()
    session.add(Subject(subject_id=subject_id, subject_title=title))
    session.commit()

    subject = get_subject(engine, subject_id)
    assert subject is not None
    assert subject.subject_title == title


def test_update_subject(engine, session, subject_id):
    session.add(Subject(subject_id=subject_id, subject_title=unique_title()))
    session.commit()

    new_title = unique_title()
    subject = session.get(Subject, subject_id)
    subject.subject_title = new_title
    session.commit()

    assert get_subject(engine, subject_id).subject_title == new_title


def test_delete_subject(engine, session, subject_id):
    session.add(Subject(subject_id=subject_id, subject_title=unique_title()))
    session.commit()
    assert get_subject(engine, subject_id) is not None

    session.delete(session.get(Subject, subject_id))
    session.commit()

    assert get_subject(engine, subject_id) is None
