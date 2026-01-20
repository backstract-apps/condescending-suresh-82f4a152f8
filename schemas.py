from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: str


class ReadUsers(BaseModel):
    name: str
    class Config:
        from_attributes = True


class Salary(BaseModel):
    income: Optional[int]=None


class ReadSalary(BaseModel):
    income: Optional[int]=None
    class Config:
        from_attributes = True




class PostSalary(BaseModel):
    income: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutSalaryId(BaseModel):
    id: int = Field(...)
    income: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSalaryIdQueryParams(BaseModel):
    """Query parameter validation for get_salary_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSalaryIdQueryParams(BaseModel):
    """Query parameter validation for delete_salary_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
