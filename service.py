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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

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


async def get_salary(db: Session):

    query = db.query(models.Salary)

    salary_all = query.all()
    salary_all = (
        [new_data.to_dict() for new_data in salary_all] if salary_all else salary_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"salary_all": salary_all},
    }
    return res


async def get_salary_id(db: Session, id: int):

    query = db.query(models.Salary)
    query = query.filter(and_(models.Salary.id == id))

    salary_one = query.first()

    salary_one = (
        (salary_one.to_dict() if hasattr(salary_one, "to_dict") else vars(salary_one))
        if salary_one
        else salary_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"salary_one": salary_one},
    }
    return res


async def post_salary(db: Session, raw_data: schemas.PostSalary):
    income: int = raw_data.income

    record_to_be_added = {"income": income}
    new_salary = models.Salary(**record_to_be_added)
    db.add(new_salary)
    db.commit()
    db.refresh(new_salary)
    salary_inserted_record = new_salary.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"salary_inserted_record": salary_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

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


async def delete_salary_id(db: Session, id: int):

    query = db.query(models.Salary)
    query = query.filter(and_(models.Salary.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        salary_deleted = record_to_delete.to_dict()
    else:
        salary_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"salary_deleted": salary_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    name: str = raw_data.name

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {"id": id, "name": name}.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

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


async def get_users(db: Session):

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


async def get_goals(db: Session):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def put_salary_id(db: Session, raw_data: schemas.PutSalaryId):
    id: int = raw_data.id
    income: int = raw_data.income

    query = db.query(models.Salary)
    query = query.filter(and_(models.Salary.id == id))
    salary_edited_record = query.first()

    if salary_edited_record:
        for key, value in {"id": id, "income": income}.items():
            setattr(salary_edited_record, key, value)

        db.commit()

        db.refresh(salary_edited_record)

        salary_edited_record = (
            salary_edited_record.to_dict()
            if hasattr(salary_edited_record, "to_dict")
            else vars(salary_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"salary_edited_record": salary_edited_record},
    }
    return res
