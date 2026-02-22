from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    user_id: Optional[Union[int, float]]=None
    department_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None


class ReadEmployees(BaseModel):
    user_id: Optional[Union[int, float]]=None
    department_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    class Config:
        from_attributes = True


class Departments(BaseModel):
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDepartments(BaseModel):
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    label: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    label: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AttendanceLogs(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    check_in_dt: Optional[Any]=None
    check_out_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadAttendanceLogs(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    check_in_dt: Optional[Any]=None
    check_out_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutDepartmentsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    user_id: Optional[Union[int, float]]=None
    department_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    label: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    employee_id: Optional[Union[int, float]]=None
    check_in_dt: Optional[str]=None
    check_out_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttendanceLogs(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    check_in_dt: Optional[str]=None
    check_out_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    label: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    department_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDepartmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_departments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttendanceLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDepartmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_departments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
