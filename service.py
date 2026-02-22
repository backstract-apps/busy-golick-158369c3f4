from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_departments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    departments_one = query.first()

    departments_one = (
        (
            departments_one.to_dict()
            if hasattr(departments_one, "to_dict")
            else vars(departments_one)
        )
        if departments_one
        else departments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_one": departments_one},
    }
    return res


async def get_departments(request: Request, db: Session):

    query = db.query(models.Departments)

    departments_all = query.all()
    departments_all = (
        [new_data.to_dict() for new_data in departments_all]
        if departments_all
        else departments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_all": departments_all},
    }
    return res


async def put_departments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDepartmentsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))
    departments_edited_record = query.first()

    if departments_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(departments_edited_record, key, value)

        db.commit()

        # db.refresh(departments_edited_record)

        departments_edited_record = (
            departments_edited_record.to_dict()
            if hasattr(departments_edited_record, "to_dict")
            else vars(departments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_edited_record": departments_edited_record},
    }
    return res


async def get_employees(request: Request, db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def post_employees(
    request: Request,
    db: Session,
    raw_data: schemas.PostEmployees,
):
    user_id: Union[int, float] = raw_data.user_id
    department_id: Union[int, float] = raw_data.department_id
    category_id: Union[int, float] = raw_data.category_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name

    record_to_be_added = {
        "user_id": user_id,
        "last_name": last_name,
        "first_name": first_name,
        "category_id": category_id,
        "department_id": department_id,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    # db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def delete_employees_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res


async def post_categories(
    request: Request,
    db: Session,
    raw_data: schemas.PostCategories,
):
    label: str = raw_data.label
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {"label": label, "created_at_dt": created_at_dt}
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    # db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def delete_categories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_attendance_logs(request: Request, db: Session):

    query = db.query(models.AttendanceLogs)

    attendance_logs_all = query.all()
    attendance_logs_all = (
        [new_data.to_dict() for new_data in attendance_logs_all]
        if attendance_logs_all
        else attendance_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_logs_all": attendance_logs_all},
    }
    return res


async def put_attendance_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAttendanceLogsId,
):
    id: Union[int, float] = raw_data.id
    employee_id: Union[int, float] = raw_data.employee_id
    check_in_dt: str = convert_to_datetime(raw_data.check_in_dt)
    check_out_dt: str = convert_to_datetime(raw_data.check_out_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AttendanceLogs)
    query = query.filter(and_(models.AttendanceLogs.id == id))
    attendance_logs_edited_record = query.first()

    if attendance_logs_edited_record:
        for key, value in {
            "id": id,
            "check_in_dt": check_in_dt,
            "employee_id": employee_id,
            "check_out_dt": check_out_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(attendance_logs_edited_record, key, value)

        db.commit()

        # db.refresh(attendance_logs_edited_record)

        attendance_logs_edited_record = (
            attendance_logs_edited_record.to_dict()
            if hasattr(attendance_logs_edited_record, "to_dict")
            else vars(attendance_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_logs_edited_record": attendance_logs_edited_record},
    }
    return res


async def delete_attendance_logs_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AttendanceLogs)
    query = query.filter(and_(models.AttendanceLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_logs_deleted = record_to_delete.to_dict()
    else:
        attendance_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_logs_deleted": attendance_logs_deleted},
    }
    return res


async def get_categories(request: Request, db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_categories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_attendance_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostAttendanceLogs,
):
    employee_id: Union[int, float] = raw_data.employee_id
    check_in_dt: str = convert_to_datetime(raw_data.check_in_dt)
    check_out_dt: str = convert_to_datetime(raw_data.check_out_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "check_in_dt": check_in_dt,
        "employee_id": employee_id,
        "check_out_dt": check_out_dt,
        "created_at_dt": created_at_dt,
    }
    new_attendance_logs = models.AttendanceLogs(**record_to_be_added)
    db.add(new_attendance_logs)
    db.commit()
    # db.refresh(new_attendance_logs)
    attendance_logs_inserted_record = new_attendance_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_logs_inserted_record": attendance_logs_inserted_record},
    }
    return res


async def get_attendance_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AttendanceLogs)
    query = query.filter(and_(models.AttendanceLogs.id == id))

    attendance_logs_one = query.first()

    attendance_logs_one = (
        (
            attendance_logs_one.to_dict()
            if hasattr(attendance_logs_one, "to_dict")
            else vars(attendance_logs_one)
        )
        if attendance_logs_one
        else attendance_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_logs_one": attendance_logs_one},
    }
    return res


async def delete_departments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        departments_deleted = record_to_delete.to_dict()
    else:
        departments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_deleted": departments_deleted},
    }
    return res


async def post_departments(
    request: Request,
    db: Session,
    raw_data: schemas.PostDepartments,
):
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {"name": name, "created_at_dt": created_at_dt}
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    # db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_inserted_record": departments_inserted_record},
    }
    return res


async def get_employees_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def put_categories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCategoriesId,
):
    id: Union[int, float] = raw_data.id
    label: str = raw_data.label
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "label": label,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        # db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def put_employees_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEmployeesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    department_id: Union[int, float] = raw_data.department_id
    category_id: Union[int, float] = raw_data.category_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "last_name": last_name,
            "first_name": first_name,
            "category_id": category_id,
            "department_id": department_id,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()

        # db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
