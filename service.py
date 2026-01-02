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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password
    updated_at: datetime.datetime = raw_data.updated_at
    age: int = raw_data.age
    file_data: str = raw_data.file_data
    created_at: datetime.datetime = raw_data.created_at
    is_active: str = raw_data.is_active
    description: str = raw_data.description
    rating: str = raw_data.rating
    reference_id: str = raw_data.reference_id

    record_to_be_added = {
        "age": age,
        "email": email,
        "rating": rating,
        "password": password,
        "username": username,
        "file_data": file_data,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "reference_id": reference_id,
    }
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


async def post_contact_submissions(
    db: Session, raw_data: schemas.PostContactSubmissions
):
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    submitted_at: datetime.datetime = raw_data.submitted_at

    record_to_be_added = {
        "name": name,
        "email": email,
        "message": message,
        "subject": subject,
        "submitted_at": submitted_at,
    }
    new_contact_submissions = models.ContactSubmissions(**record_to_be_added)
    db.add(new_contact_submissions)
    db.commit()
    db.refresh(new_contact_submissions)
    contact_submissions_inserted_record = new_contact_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_inserted_record": contact_submissions_inserted_record
        },
    }
    return res


async def put_test_id(db: Session, raw_data: schemas.PutTestId):
    id: int = raw_data.id
    test2: datetime.datetime = raw_data.test2
    test3: datetime.datetime = raw_data.test3
    test4: str = raw_data.test4
    test5: int = raw_data.test5
    test6: str = raw_data.test6
    test8: str = raw_data.test8
    test9: str = raw_data.test9
    test10: str = raw_data.test10
    test11: str = raw_data.test11

    query = db.query(models.Test)
    query = query.filter(and_(models.Test.id == id))
    test_edited_record = query.first()

    if test_edited_record:
        for key, value in {
            "id": id,
            "test2": test2,
            "test3": test3,
            "test4": test4,
            "test5": test5,
            "test6": test6,
            "test8": test8,
            "test9": test9,
            "test10": test10,
            "test11": test11,
        }.items():
            setattr(test_edited_record, key, value)

        db.commit()

        db.refresh(test_edited_record)

        test_edited_record = (
            test_edited_record.to_dict()
            if hasattr(test_edited_record, "to_dict")
            else vars(test_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_edited_record": test_edited_record},
    }
    return res


async def delete_test_id(db: Session, id: int):

    query = db.query(models.Test)
    query = query.filter(and_(models.Test.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        test_deleted = record_to_delete.to_dict()
    else:
        test_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_deleted": test_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password
    updated_at: datetime.datetime = raw_data.updated_at
    age: int = raw_data.age
    file_data: str = raw_data.file_data
    created_at: datetime.datetime = raw_data.created_at
    is_active: str = raw_data.is_active
    description: str = raw_data.description
    rating: str = raw_data.rating
    reference_id: str = raw_data.reference_id

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "email": email,
            "rating": rating,
            "password": password,
            "username": username,
            "file_data": file_data,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "reference_id": reference_id,
        }.items():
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


async def post_test(db: Session, raw_data: schemas.PostTest):
    test2: datetime.datetime = raw_data.test2
    test3: datetime.datetime = raw_data.test3
    test4: str = raw_data.test4
    test5: int = raw_data.test5
    test6: str = raw_data.test6
    test8: str = raw_data.test8
    test9: str = raw_data.test9
    test10: str = raw_data.test10
    test11: str = raw_data.test11

    record_to_be_added = {
        "test2": test2,
        "test3": test3,
        "test4": test4,
        "test5": test5,
        "test6": test6,
        "test8": test8,
        "test9": test9,
        "test10": test10,
        "test11": test11,
    }
    new_test = models.Test(**record_to_be_added)
    db.add(new_test)
    db.commit()
    db.refresh(new_test)
    test_inserted_record = new_test.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_inserted_record": test_inserted_record},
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


async def get_contact_submissions(db: Session):

    query = db.query(models.ContactSubmissions)

    contact_submissions_all = query.all()
    contact_submissions_all = (
        [new_data.to_dict() for new_data in contact_submissions_all]
        if contact_submissions_all
        else contact_submissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_all": contact_submissions_all},
    }
    return res


async def delete_contact_submissions_id(db: Session, id: int):

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contact_submissions_deleted = record_to_delete.to_dict()
    else:
        contact_submissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_deleted": contact_submissions_deleted},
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


async def put_contact_submissions_id(
    db: Session, raw_data: schemas.PutContactSubmissionsId
):
    id: int = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    submitted_at: datetime.datetime = raw_data.submitted_at

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))
    contact_submissions_edited_record = query.first()

    if contact_submissions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "message": message,
            "subject": subject,
            "submitted_at": submitted_at,
        }.items():
            setattr(contact_submissions_edited_record, key, value)

        db.commit()

        db.refresh(contact_submissions_edited_record)

        contact_submissions_edited_record = (
            contact_submissions_edited_record.to_dict()
            if hasattr(contact_submissions_edited_record, "to_dict")
            else vars(contact_submissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_edited_record": contact_submissions_edited_record
        },
    }
    return res


async def get_test(db: Session):

    query = db.query(models.Test)

    test_all = query.all()
    test_all = [new_data.to_dict() for new_data in test_all] if test_all else test_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_all": test_all},
    }
    return res


async def get_contact_submissions_id(db: Session, id: int):

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))

    contact_submissions_one = query.first()

    contact_submissions_one = (
        (
            contact_submissions_one.to_dict()
            if hasattr(contact_submissions_one, "to_dict")
            else vars(contact_submissions_one)
        )
        if contact_submissions_one
        else contact_submissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_one": contact_submissions_one},
    }
    return res


async def get_test_id(db: Session, id: int):

    query = db.query(models.Test)
    query = query.filter(and_(models.Test.id == id))

    test_one = query.first()

    test_one = (
        (test_one.to_dict() if hasattr(test_one, "to_dict") else vars(test_one))
        if test_one
        else test_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_one": test_one},
    }
    return res
