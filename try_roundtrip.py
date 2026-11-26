from sqlalchemy import delete, select

from db import SessionLocal
from models import Course, Enrollment, Student

with SessionLocal() as db:
    student = Student(name="Roundtrip Test", email="roundtrip@example.com")
    db.add(student)
    db.commit()
    db.refresh(student)
    print("created student:", student.id, student.email)

    enrollment = Enrollment(course_id="api-design", student_id=student.id)
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    print("created enrollment:", enrollment.id)

    stmt = (
        select(Enrollment, Course.title, Student.name)
        .join(Enrollment.course)
        .join(Enrollment.student)
        .where(Enrollment.id == enrollment.id)
    )
    row = db.execute(stmt).one()
    print("joined:", row[1], "for", row[2])

    db.execute(delete(Enrollment).where(Enrollment.id == enrollment.id))
    db.execute(delete(Student).where(Student.id == student.id))
    db.commit()
    print("cleaned up test rows")