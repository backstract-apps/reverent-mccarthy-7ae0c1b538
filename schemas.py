from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action: str
    entity_type: str
    entity_id: int
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    performed_at_dt: Optional[Any]=None


class ReadAuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action: str
    entity_type: str
    entity_id: int
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    performed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Items(BaseModel):
    name: str
    description: Optional[str]=None
    unit_of_measure: Optional[str]=None
    default_tax_rate: Optional[float]=None
    default_purchase_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadItems(BaseModel):
    name: str
    description: Optional[str]=None
    unit_of_measure: Optional[str]=None
    default_tax_rate: Optional[float]=None
    default_purchase_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PurchaseLineItems(BaseModel):
    purchase_id: int
    item_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: float
    unit: Optional[str]=None
    rate: float
    discount_pct: Optional[float]=None
    tax_rate: Optional[float]=None
    line_total: Optional[float]=None
    sort_order: Optional[Union[int, float]]=None


class ReadPurchaseLineItems(BaseModel):
    purchase_id: int
    item_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: float
    unit: Optional[str]=None
    rate: float
    discount_pct: Optional[float]=None
    tax_rate: Optional[float]=None
    line_total: Optional[float]=None
    sort_order: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Purchases(BaseModel):
    vendor_id: int
    invoice_number: str
    invoice_date_dt: Any
    entry_date_dt: Optional[Any]=None
    status: Optional[str]=None
    subtotal: Optional[float]=None
    total_tax: Optional[float]=None
    total_discount: Optional[float]=None
    grand_total: Optional[float]=None
    notes: Optional[str]=None
    created_by: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPurchases(BaseModel):
    vendor_id: int
    invoice_number: str
    invoice_date_dt: Any
    entry_date_dt: Optional[Any]=None
    status: Optional[str]=None
    subtotal: Optional[float]=None
    total_tax: Optional[float]=None
    total_discount: Optional[float]=None
    grand_total: Optional[float]=None
    notes: Optional[str]=None
    created_by: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserRoles(BaseModel):
    user_id: int
    role: str
    assigned_at_dt: Optional[Any]=None
    assigned_by: Optional[Union[int, float]]=None


class ReadUserRoles(BaseModel):
    user_id: int
    role: str
    assigned_at_dt: Optional[Any]=None
    assigned_by: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Vendors(BaseModel):
    name: str
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    payment_terms: Optional[str]=None
    tax_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadVendors(BaseModel):
    name: str
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    payment_terms: Optional[str]=None
    tax_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPurchases(BaseModel):
    vendor_id: int = Field(...)
    invoice_number: str = Field(..., max_length=100)
    invoice_date_dt: str = Field(..., max_length=100)
    entry_date_dt: Optional[str]=None
    status: Optional[str]=None
    subtotal: Optional[Any]=None
    total_tax: Optional[Any]=None
    total_discount: Optional[Any]=None
    grand_total: Optional[Any]=None
    notes: Optional[str]=None
    created_by: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPurchasesId(BaseModel):
    id: str = Field(..., max_length=100)
    vendor_id: int = Field(...)
    invoice_number: str = Field(..., max_length=100)
    invoice_date_dt: str = Field(..., max_length=100)
    entry_date_dt: Optional[str]=None
    status: Optional[str]=None
    subtotal: Optional[Any]=None
    total_tax: Optional[Any]=None
    total_discount: Optional[Any]=None
    grand_total: Optional[Any]=None
    notes: Optional[str]=None
    created_by: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVendors(BaseModel):
    name: str = Field(..., max_length=255)
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    payment_terms: Optional[str]=None
    tax_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVendorsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    payment_terms: Optional[str]=None
    tax_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserRoles(BaseModel):
    user_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=20)
    assigned_at_dt: Optional[str]=None
    assigned_by: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutUserRolesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=20)
    assigned_at_dt: Optional[str]=None
    assigned_by: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostAuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action: str = Field(..., max_length=50)
    entity_type: str = Field(..., max_length=50)
    entity_id: Union[int, float] = Field(...)
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    performed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    action: str = Field(..., max_length=50)
    entity_type: str = Field(..., max_length=50)
    entity_id: Union[int, float] = Field(...)
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    performed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPurchaseLineItems(BaseModel):
    purchase_id: Union[int, float] = Field(...)
    item_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: Any = Field(...)
    unit: Optional[str]=None
    rate: Any = Field(...)
    discount_pct: Optional[Any]=None
    tax_rate: Optional[Any]=None
    line_total: Optional[Any]=None
    sort_order: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPurchaseLineItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    purchase_id: Union[int, float] = Field(...)
    item_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: Any = Field(...)
    unit: Optional[str]=None
    rate: Any = Field(...)
    discount_pct: Optional[Any]=None
    tax_rate: Optional[Any]=None
    line_total: Optional[Any]=None
    sort_order: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostItems(BaseModel):
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    unit_of_measure: Optional[str]=None
    default_tax_rate: Optional[Any]=None
    default_purchase_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    unit_of_measure: Optional[str]=None
    default_tax_rate: Optional[Any]=None
    default_purchase_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPurchasesIdQueryParams(BaseModel):
    """Query parameter validation for get_purchases_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePurchasesIdQueryParams(BaseModel):
    """Query parameter validation for delete_purchases_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVendorsIdQueryParams(BaseModel):
    """Query parameter validation for get_vendors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserRolesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserRolesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVendorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_vendors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPurchaseLineItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_purchase_line_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePurchaseLineItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_purchase_line_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
