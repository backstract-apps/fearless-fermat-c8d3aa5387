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
from resources import ResourceManager

import httpx


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def post_string(request: Request, db: Session, resources: ResourceManager):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_ifelse(request: Request, db: Session, resources: ResourceManager):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_ifelse(request: Request, db: Session, resources: ResourceManager):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_upload(
    request: Request, db: Session, resources: ResourceManager, file: UploadFile
):

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info(
        "resource_storage_7fc8f35a8fbf4241b8aff9c48b293604"
    )
    api_base_path = resources.get_api_base_path(resource_type)

    # Stream file without loading into memory
    await file.seek(0)  # Reset file pointer
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = file.filename

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={
                "file": (
                    upload_params.get("object_key", file.filename),
                    file.file,
                    file.content_type,
                )
            },
            params=upload_params,
        )
        response_data = upload_response.json()
    upload_file = response_data.get("value", response_data)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"upload": upload_file},
    }
    return res


async def post_loop(
    request: Request, db: Session, resources: ResourceManager, i: Union[int, float]
):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_ifelse_copy(request: Request, db: Session, resources: ResourceManager):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_upload_copy(
    request: Request, db: Session, resources: ResourceManager, file: UploadFile
):

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info(
        "resource_storage_7fc8f35a8fbf4241b8aff9c48b293604"
    )
    api_base_path = resources.get_api_base_path(resource_type)

    # Stream file without loading into memory
    await file.seek(0)  # Reset file pointer
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = file.filename

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={
                "file": (
                    upload_params.get("object_key", file.filename),
                    file.file,
                    file.content_type,
                )
            },
            params=upload_params,
        )
        response_data = upload_response.json()
    upload_file = response_data.get("value", response_data)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"upload": upload_file},
    }
    return res


async def post_secuirty(request: Request, db: Session, resources: ResourceManager):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_dictionary(
    request: Request, db: Session, resources: ResourceManager, i: Union[int, float]
):

    dict = {}  # Creating new dict

    dict["1"] = i

    dict["2"] = i

    dictvalue = dict.get("1")

    keyofdict = list(dict.keys())

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"getdict": dictvalue, "dictionary": dict, "keysofdict": keyofdict},
    }
    return res


async def get_categories_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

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


async def post_categories(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostCategories,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name

    record_to_be_added = {"name": name, "user_id": user_id}
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def delete_categories_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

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


async def post_mayson_request_logger(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostMaysonRequestLogger,
):
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    query_params: str = raw_data.query_params
    style: str = raw_data.style
    message: str = raw_data.message

    record_to_be_added = {
        "path": path,
        "style": style,
        "method": method,
        "ts_utc": ts_utc,
        "message": message,
        "client_ip": client_ip,
        "user_agent": user_agent,
        "duration_ms": duration_ms,
        "status_code": status_code,
        "query_params": query_params,
        "content_length": content_length,
    }
    new_mayson_request_logger = models.MaysonRequestLogger(**record_to_be_added)
    db.add(new_mayson_request_logger)
    db.commit()
    db.refresh(new_mayson_request_logger)
    mayson_request_logger_inserted_record = new_mayson_request_logger.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_inserted_record": mayson_request_logger_inserted_record
        },
    }
    return res


async def delete_mayson_request_logger_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_request_logger_deleted = record_to_delete.to_dict()
    else:
        mayson_request_logger_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_deleted": mayson_request_logger_deleted},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email

    record_to_be_added = {"name": name, "email": email}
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


async def delete_users_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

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


async def post_expenses(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostExpenses,
):
    user_id: Union[int, float] = raw_data.user_id
    category_id: Union[int, float] = raw_data.category_id
    amount: float = raw_data.amount

    record_to_be_added = {
        "amount": amount,
        "user_id": user_id,
        "category_id": category_id,
    }
    new_expenses = models.Expenses(**record_to_be_added)
    db.add(new_expenses)
    db.commit()
    db.refresh(new_expenses)
    expenses_inserted_record = new_expenses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_inserted_record": expenses_inserted_record},
    }
    return res


async def delete_expenses_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        expenses_deleted = record_to_delete.to_dict()
    else:
        expenses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_deleted": expenses_deleted},
    }
    return res


async def get_categories(request: Request, db: Session, resources: ResourceManager):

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


async def get_mayson_request_logger_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    mayson_request_logger_one = query.first()

    mayson_request_logger_one = (
        (
            mayson_request_logger_one.to_dict()
            if hasattr(mayson_request_logger_one, "to_dict")
            else vars(mayson_request_logger_one)
        )
        if mayson_request_logger_one
        else mayson_request_logger_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_one": mayson_request_logger_one},
    }
    return res


async def put_expenses_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutExpensesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    category_id: Union[int, float] = raw_data.category_id
    amount: float = raw_data.amount

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))
    expenses_edited_record = query.first()

    if expenses_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "user_id": user_id,
            "category_id": category_id,
        }.items():
            setattr(expenses_edited_record, key, value)

        db.commit()

        db.refresh(expenses_edited_record)

        expenses_edited_record = (
            expenses_edited_record.to_dict()
            if hasattr(expenses_edited_record, "to_dict")
            else vars(expenses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_edited_record": expenses_edited_record},
    }
    return res


async def get_users(request: Request, db: Session, resources: ResourceManager):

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


async def get_mayson_request_logger(
    request: Request, db: Session, resources: ResourceManager
):

    query = db.query(models.MaysonRequestLogger)

    mayson_request_logger_all = query.all()
    mayson_request_logger_all = (
        [new_data.to_dict() for new_data in mayson_request_logger_all]
        if mayson_request_logger_all
        else mayson_request_logger_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_all": mayson_request_logger_all},
    }
    return res


async def get_expenses(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Expenses)

    expenses_all = query.all()
    expenses_all = (
        [new_data.to_dict() for new_data in expenses_all]
        if expenses_all
        else expenses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_all": expenses_all},
    }
    return res


async def get_users_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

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


async def get_expenses_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    expenses_one = query.first()

    expenses_one = (
        (
            expenses_one.to_dict()
            if hasattr(expenses_one, "to_dict")
            else vars(expenses_one)
        )
        if expenses_one
        else expenses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_one": expenses_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {"id": id, "name": name, "email": email}.items():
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


async def put_categories_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutCategoriesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {"id": id, "name": name, "user_id": user_id}.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        db.refresh(categories_edited_record)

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


async def put_mayson_request_logger_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutMaysonRequestLoggerId,
):
    id: Union[int, float] = raw_data.id
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    query_params: str = raw_data.query_params
    style: str = raw_data.style
    message: str = raw_data.message

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))
    mayson_request_logger_edited_record = query.first()

    if mayson_request_logger_edited_record:
        for key, value in {
            "id": id,
            "path": path,
            "style": style,
            "method": method,
            "ts_utc": ts_utc,
            "message": message,
            "client_ip": client_ip,
            "user_agent": user_agent,
            "duration_ms": duration_ms,
            "status_code": status_code,
            "query_params": query_params,
            "content_length": content_length,
        }.items():
            setattr(mayson_request_logger_edited_record, key, value)

        db.commit()

        db.refresh(mayson_request_logger_edited_record)

        mayson_request_logger_edited_record = (
            mayson_request_logger_edited_record.to_dict()
            if hasattr(mayson_request_logger_edited_record, "to_dict")
            else vars(mayson_request_logger_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_edited_record": mayson_request_logger_edited_record
        },
    }
    return res
