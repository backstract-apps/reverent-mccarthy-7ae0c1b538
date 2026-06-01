from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class AuditLogs(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    action = Column(String)
    entity_type = Column(String)
    entity_id = Column(Integer)
    old_value = Column(String, nullable=True)
    new_value = Column(String, nullable=True)
    performed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Items(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    description = Column(String, nullable=True)
    unit_of_measure = Column(String, nullable=True)
    default_tax_rate = Column(Float, nullable=True)
    default_purchase_rate = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PurchaseLineItems(Base):
    __tablename__ = "purchase_line_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    purchase_id = Column(Integer)
    item_id = Column(Integer, nullable=True)
    description = Column(String, nullable=True)
    quantity = Column(Float)
    unit = Column(String, nullable=True)
    rate = Column(Float)
    discount_pct = Column(Float, nullable=True)
    tax_rate = Column(Float, nullable=True)
    line_total = Column(Float, nullable=True)
    sort_order = Column(Integer, nullable=True)


class Purchases(Base):
    __tablename__ = "purchases"

    id = Column(Integer, primary_key=True, autoincrement=True)
    vendor_id = Column(Integer)
    invoice_number = Column(String)
    invoice_date_dt = Column(DateTime, server_default=text_sql("now()"))
    entry_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    status = Column(String, nullable=True)
    subtotal = Column(Float, nullable=True)
    total_tax = Column(Float, nullable=True)
    total_discount = Column(Float, nullable=True)
    grand_total = Column(Float, nullable=True)
    notes = Column(String, nullable=True)
    created_by = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserRoles(Base):
    __tablename__ = "user_roles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    role = Column(String)
    assigned_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    assigned_by = Column(Integer, nullable=True)


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Vendors(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    contact_person = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    email = Column(String, nullable=True)
    address = Column(String, nullable=True)
    payment_terms = Column(String, nullable=True)
    tax_id = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


