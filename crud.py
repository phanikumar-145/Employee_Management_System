import models
from sqlalchemy.orm import Session


def create_employee(db: Session, emp):
    new_emp = models.Employee(
        name=emp.name,
        email=emp.email,
        department=emp.department
    )
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp


def get_employees(db: Session):
    return db.query(models.Employee).all()


def get_employee(db: Session, emp_id: int):
    return db.query(models.Employee).filter(models.Employee.id == emp_id).first()


def update_employee(db: Session, emp_id: int, emp):
    db_emp = get_employee(db, emp_id)

    if db_emp:
        db_emp.name = emp.name
        db_emp.email = emp.email
        db_emp.department = emp.department
        db.commit()
        db.refresh(db_emp)

    return db_emp


def delete_employee(db: Session, emp_id: int):
    db_emp = get_employee(db, emp_id)

    if db_emp:
        db.delete(db_emp)
        db.commit()

    return db_emp