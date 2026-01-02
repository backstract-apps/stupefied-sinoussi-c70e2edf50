from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None


class ReadContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Test(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None


class ReadTest(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[int]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[int]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[Any]=None
    age: Optional[int]=None
    file_data: Optional[str]=None
    created_at: Optional[Any]=None
    is_active: Optional[str]=None
    description: Optional[str]=None
    rating: Optional[str]=None
    reference_id: Optional[str]=None

    class Config:
        from_attributes = True



class PostContactSubmissions(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    subject: Optional[str]=None
    message: str = Field(..., max_length=100)
    submitted_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTestId(BaseModel):
    id: int = Field(...)
    test2: Optional[Any]=None
    test3: Optional[Any]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[str]=None
    test8: Optional[str]=None
    test9: Optional[str]=None
    test10: Optional[str]=None
    test11: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[Any]=None
    age: Optional[int]=None
    file_data: Optional[str]=None
    created_at: Optional[Any]=None
    is_active: Optional[str]=None
    description: Optional[str]=None
    rating: Optional[str]=None
    reference_id: Optional[str]=None

    class Config:
        from_attributes = True



class PostTest(BaseModel):
    test2: Optional[Any]=None
    test3: Optional[Any]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[str]=None
    test8: Optional[str]=None
    test9: Optional[str]=None
    test10: Optional[str]=None
    test11: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactSubmissionsId(BaseModel):
    id: int = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    subject: Optional[str]=None
    message: str = Field(..., max_length=100)
    submitted_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTestIdQueryParams(BaseModel):
    """Query parameter validation for delete_test_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contact_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_contact_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTestIdQueryParams(BaseModel):
    """Query parameter validation for get_test_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
