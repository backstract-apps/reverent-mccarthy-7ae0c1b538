from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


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


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_vendors(
    request: Request,
    db: Session,
):

    query = db.query(models.Vendors)

    vendors_all = query.all()
    vendors_all = (
        [new_data.to_dict() for new_data in vendors_all] if vendors_all else vendors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_all": vendors_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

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


async def get_items(
    request: Request,
    db: Session,
):

    query = db.query(models.Items)

    items_all = query.all()
    items_all = (
        [new_data.to_dict() for new_data in items_all] if items_all else items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_all": items_all},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJza3NwLmRhaGlzYXJAZ21haWwuY29tIiwgInVzZXJfaWQiOiAiYzllNjdkZWE2NmIwNGRmMDlkMjE5MDlhZTUzMGIxNGIiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjEwMSIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiUy5LLlMuUCIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc4MDkwMTUzMSwgImV4cGlyeV90aW1lIjogMTc4MDkwMTUzMX01MIRE6eFcsaJBYM7bKZgEx11ejo6EtFMoRP9T-d490VNFO9pF8TjhrzKH_LrD_fFfNYqKCXb3ebtyPkFy7sgE",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_5be855e4cdac43b6a4535fe38554f799",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """jlTjgjB0nAQmj4dC1txM8OTR5A5smZ_nKAHqerJFZ44="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_purchases(
    request: Request,
    db: Session,
):

    query = db.query(models.Purchases)

    purchases_all = query.all()
    purchases_all = (
        [new_data.to_dict() for new_data in purchases_all]
        if purchases_all
        else purchases_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchases_all": purchases_all},
    }
    return res


async def get_purchases_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Purchases)
    query = query.filter(and_(models.Purchases.id == id))

    purchases_one = query.first()

    purchases_one = (
        (
            purchases_one.to_dict()
            if hasattr(purchases_one, "to_dict")
            else vars(purchases_one)
        )
        if purchases_one
        else purchases_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchases_one": purchases_one},
    }
    return res


async def post_purchases(
    request: Request,
    db: Session,
    raw_data: schemas.PostPurchases,
):
    vendor_id: Union[int, float] = raw_data.vendor_id
    invoice_number: str = raw_data.invoice_number
    invoice_date_dt: str = convert_to_datetime(raw_data.invoice_date_dt)
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)
    status: str = raw_data.status
    subtotal: float = raw_data.subtotal
    total_tax: float = raw_data.total_tax
    total_discount: float = raw_data.total_discount
    grand_total: float = raw_data.grand_total
    notes: str = raw_data.notes
    created_by: Union[int, float] = raw_data.created_by
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "subtotal": subtotal,
        "total_tax": total_tax,
        "vendor_id": vendor_id,
        "created_by": created_by,
        "grand_total": grand_total,
        "created_at_dt": created_at_dt,
        "entry_date_dt": entry_date_dt,
        "updated_at_dt": updated_at_dt,
        "invoice_number": invoice_number,
        "total_discount": total_discount,
        "invoice_date_dt": invoice_date_dt,
    }
    new_purchases = models.Purchases(**record_to_be_added)
    db.add(new_purchases)
    db.commit()
    db.refresh(new_purchases)
    purchases_inserted_record = new_purchases.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchases_inserted_record": purchases_inserted_record},
    }
    return res


async def put_purchases_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPurchasesId,
):
    id: str = raw_data.id
    vendor_id: Union[int, float] = raw_data.vendor_id
    invoice_number: str = raw_data.invoice_number
    invoice_date_dt: str = convert_to_datetime(raw_data.invoice_date_dt)
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)
    status: str = raw_data.status
    subtotal: float = raw_data.subtotal
    total_tax: float = raw_data.total_tax
    total_discount: float = raw_data.total_discount
    grand_total: float = raw_data.grand_total
    notes: str = raw_data.notes
    created_by: Union[int, float] = raw_data.created_by
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Purchases)
    query = query.filter(and_(models.Purchases.id == id))
    purchases_edited_record = query.first()

    if purchases_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "subtotal": subtotal,
            "total_tax": total_tax,
            "vendor_id": vendor_id,
            "created_by": created_by,
            "grand_total": grand_total,
            "created_at_dt": created_at_dt,
            "entry_date_dt": entry_date_dt,
            "updated_at_dt": updated_at_dt,
            "invoice_number": invoice_number,
            "total_discount": total_discount,
            "invoice_date_dt": invoice_date_dt,
        }.items():
            setattr(purchases_edited_record, key, value)

        db.commit()

        db.refresh(purchases_edited_record)

        purchases_edited_record = (
            purchases_edited_record.to_dict()
            if hasattr(purchases_edited_record, "to_dict")
            else vars(purchases_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchases_edited_record": purchases_edited_record},
    }
    return res


async def delete_purchases_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Purchases)
    query = query.filter(and_(models.Purchases.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        purchases_deleted = record_to_delete.to_dict()
    else:
        purchases_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchases_deleted": purchases_deleted},
    }
    return res


async def get_vendors_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))

    vendors_one = query.first()

    vendors_one = (
        (
            vendors_one.to_dict()
            if hasattr(vendors_one, "to_dict")
            else vars(vendors_one)
        )
        if vendors_one
        else vendors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_one": vendors_one},
    }
    return res


async def post_vendors(
    request: Request,
    db: Session,
    raw_data: schemas.PostVendors,
):
    name: str = raw_data.name
    contact_person: str = raw_data.contact_person
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    payment_terms: str = raw_data.payment_terms
    tax_id: str = raw_data.tax_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "phone": phone,
        "tax_id": tax_id,
        "address": address,
        "created_at_dt": created_at_dt,
        "payment_terms": payment_terms,
        "contact_person": contact_person,
    }
    new_vendors = models.Vendors(**record_to_be_added)
    db.add(new_vendors)
    db.commit()
    db.refresh(new_vendors)
    vendors_inserted_record = new_vendors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_inserted_record": vendors_inserted_record},
    }
    return res


async def put_vendors_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVendorsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    contact_person: str = raw_data.contact_person
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    payment_terms: str = raw_data.payment_terms
    tax_id: str = raw_data.tax_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))
    vendors_edited_record = query.first()

    if vendors_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "phone": phone,
            "tax_id": tax_id,
            "address": address,
            "created_at_dt": created_at_dt,
            "payment_terms": payment_terms,
            "contact_person": contact_person,
        }.items():
            setattr(vendors_edited_record, key, value)

        db.commit()

        db.refresh(vendors_edited_record)

        vendors_edited_record = (
            vendors_edited_record.to_dict()
            if hasattr(vendors_edited_record, "to_dict")
            else vars(vendors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_edited_record": vendors_edited_record},
    }
    return res


async def get_audit_logs(
    request: Request,
    db: Session,
):

    query = db.query(models.AuditLogs)

    audit_logs_all = query.all()
    audit_logs_all = (
        [new_data.to_dict() for new_data in audit_logs_all]
        if audit_logs_all
        else audit_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_all": audit_logs_all},
    }
    return res


async def get_audit_logs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    audit_logs_one = query.first()

    audit_logs_one = (
        (
            audit_logs_one.to_dict()
            if hasattr(audit_logs_one, "to_dict")
            else vars(audit_logs_one)
        )
        if audit_logs_one
        else audit_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_one": audit_logs_one},
    }
    return res


async def get_user_roles(
    request: Request,
    db: Session,
):

    query = db.query(models.UserRoles)

    user_roles_all = query.all()
    user_roles_all = (
        [new_data.to_dict() for new_data in user_roles_all]
        if user_roles_all
        else user_roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_all": user_roles_all},
    }
    return res


async def get_user_roles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.id == id))

    user_roles_one = query.first()

    user_roles_one = (
        (
            user_roles_one.to_dict()
            if hasattr(user_roles_one, "to_dict")
            else vars(user_roles_one)
        )
        if user_roles_one
        else user_roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_one": user_roles_one},
    }
    return res


async def post_user_roles(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserRoles,
):
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    assigned_at_dt: str = convert_to_datetime(raw_data.assigned_at_dt)
    assigned_by: Union[int, float] = raw_data.assigned_by

    record_to_be_added = {
        "role": role,
        "user_id": user_id,
        "assigned_by": assigned_by,
        "assigned_at_dt": assigned_at_dt,
    }
    new_user_roles = models.UserRoles(**record_to_be_added)
    db.add(new_user_roles)
    db.commit()
    db.refresh(new_user_roles)
    user_roles_inserted_record = new_user_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_inserted_record": user_roles_inserted_record},
    }
    return res


async def put_user_roles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserRolesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    assigned_at_dt: str = convert_to_datetime(raw_data.assigned_at_dt)
    assigned_by: Union[int, float] = raw_data.assigned_by

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.id == id))
    user_roles_edited_record = query.first()

    if user_roles_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "user_id": user_id,
            "assigned_by": assigned_by,
            "assigned_at_dt": assigned_at_dt,
        }.items():
            setattr(user_roles_edited_record, key, value)

        db.commit()

        db.refresh(user_roles_edited_record)

        user_roles_edited_record = (
            user_roles_edited_record.to_dict()
            if hasattr(user_roles_edited_record, "to_dict")
            else vars(user_roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_edited_record": user_roles_edited_record},
    }
    return res


async def post_audit_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostAuditLogs,
):
    user_id: Union[int, float] = raw_data.user_id
    action: str = raw_data.action
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    old_value: str = raw_data.old_value
    new_value: str = raw_data.new_value
    performed_at_dt: str = convert_to_datetime(raw_data.performed_at_dt)

    record_to_be_added = {
        "action": action,
        "user_id": user_id,
        "entity_id": entity_id,
        "new_value": new_value,
        "old_value": old_value,
        "entity_type": entity_type,
        "performed_at_dt": performed_at_dt,
    }
    new_audit_logs = models.AuditLogs(**record_to_be_added)
    db.add(new_audit_logs)
    db.commit()
    db.refresh(new_audit_logs)
    audit_logs_inserted_record = new_audit_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_inserted_record": audit_logs_inserted_record},
    }
    return res


async def put_audit_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAuditLogsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    action: str = raw_data.action
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    old_value: str = raw_data.old_value
    new_value: str = raw_data.new_value
    performed_at_dt: str = convert_to_datetime(raw_data.performed_at_dt)

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))
    audit_logs_edited_record = query.first()

    if audit_logs_edited_record:
        for key, value in {
            "id": id,
            "action": action,
            "user_id": user_id,
            "entity_id": entity_id,
            "new_value": new_value,
            "old_value": old_value,
            "entity_type": entity_type,
            "performed_at_dt": performed_at_dt,
        }.items():
            setattr(audit_logs_edited_record, key, value)

        db.commit()

        db.refresh(audit_logs_edited_record)

        audit_logs_edited_record = (
            audit_logs_edited_record.to_dict()
            if hasattr(audit_logs_edited_record, "to_dict")
            else vars(audit_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_edited_record": audit_logs_edited_record},
    }
    return res


async def delete_audit_logs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audit_logs_deleted = record_to_delete.to_dict()
    else:
        audit_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_deleted": audit_logs_deleted},
    }
    return res


async def delete_user_roles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_roles_deleted = record_to_delete.to_dict()
    else:
        user_roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_deleted": user_roles_deleted},
    }
    return res


async def delete_vendors_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vendors_deleted = record_to_delete.to_dict()
    else:
        vendors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_deleted": vendors_deleted},
    }
    return res


async def get_purchase_line_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseLineItems)
    query = query.filter(and_(models.PurchaseLineItems.id == id))

    purchase_line_items_one = query.first()

    purchase_line_items_one = (
        (
            purchase_line_items_one.to_dict()
            if hasattr(purchase_line_items_one, "to_dict")
            else vars(purchase_line_items_one)
        )
        if purchase_line_items_one
        else purchase_line_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_line_items_one": purchase_line_items_one},
    }
    return res


async def post_purchase_line_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostPurchaseLineItems,
):
    purchase_id: Union[int, float] = raw_data.purchase_id
    item_id: Union[int, float] = raw_data.item_id
    description: str = raw_data.description
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit
    rate: float = raw_data.rate
    discount_pct: float = raw_data.discount_pct
    tax_rate: float = raw_data.tax_rate
    line_total: float = raw_data.line_total
    sort_order: Union[int, float] = raw_data.sort_order

    record_to_be_added = {
        "rate": rate,
        "unit": unit,
        "item_id": item_id,
        "quantity": quantity,
        "tax_rate": tax_rate,
        "line_total": line_total,
        "sort_order": sort_order,
        "description": description,
        "purchase_id": purchase_id,
        "discount_pct": discount_pct,
    }
    new_purchase_line_items = models.PurchaseLineItems(**record_to_be_added)
    db.add(new_purchase_line_items)
    db.commit()
    db.refresh(new_purchase_line_items)
    purchase_line_items_inserted_record = new_purchase_line_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "purchase_line_items_inserted_record": purchase_line_items_inserted_record
        },
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """jlTjgjB0nAQmj4dC1txM8OTR5A5smZ_nKAHqerJFZ44="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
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


async def get_purchase_line_items(
    request: Request,
    db: Session,
):

    query = db.query(models.PurchaseLineItems)

    purchase_line_items_all = query.all()
    purchase_line_items_all = (
        [new_data.to_dict() for new_data in purchase_line_items_all]
        if purchase_line_items_all
        else purchase_line_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_line_items_all": purchase_line_items_all},
    }
    return res


async def put_purchase_line_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPurchaseLineItemsId,
):
    id: str = raw_data.id
    purchase_id: Union[int, float] = raw_data.purchase_id
    item_id: Union[int, float] = raw_data.item_id
    description: str = raw_data.description
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit
    rate: float = raw_data.rate
    discount_pct: float = raw_data.discount_pct
    tax_rate: float = raw_data.tax_rate
    line_total: float = raw_data.line_total
    sort_order: Union[int, float] = raw_data.sort_order

    query = db.query(models.PurchaseLineItems)
    query = query.filter(and_(models.PurchaseLineItems.id == id))
    purchase_line_items_edited_record = query.first()

    if purchase_line_items_edited_record:
        for key, value in {
            "id": id,
            "rate": rate,
            "unit": unit,
            "item_id": item_id,
            "quantity": quantity,
            "tax_rate": tax_rate,
            "line_total": line_total,
            "sort_order": sort_order,
            "description": description,
            "purchase_id": purchase_id,
            "discount_pct": discount_pct,
        }.items():
            setattr(purchase_line_items_edited_record, key, value)

        db.commit()

        db.refresh(purchase_line_items_edited_record)

        purchase_line_items_edited_record = (
            purchase_line_items_edited_record.to_dict()
            if hasattr(purchase_line_items_edited_record, "to_dict")
            else vars(purchase_line_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "purchase_line_items_edited_record": purchase_line_items_edited_record
        },
    }
    return res


async def delete_purchase_line_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseLineItems)
    query = query.filter(and_(models.PurchaseLineItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        purchase_line_items_deleted = record_to_delete.to_dict()
    else:
        purchase_line_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_line_items_deleted": purchase_line_items_deleted},
    }
    return res


async def get_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Items)
    query = query.filter(and_(models.Items.id == id))

    items_one = query.first()

    items_one = (
        (items_one.to_dict() if hasattr(items_one, "to_dict") else vars(items_one))
        if items_one
        else items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_one": items_one},
    }
    return res


async def post_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostItems,
):
    name: str = raw_data.name
    description: str = raw_data.description
    unit_of_measure: str = raw_data.unit_of_measure
    default_tax_rate: float = raw_data.default_tax_rate
    default_purchase_rate: float = raw_data.default_purchase_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "description": description,
        "created_at_dt": created_at_dt,
        "unit_of_measure": unit_of_measure,
        "default_tax_rate": default_tax_rate,
        "default_purchase_rate": default_purchase_rate,
    }
    new_items = models.Items(**record_to_be_added)
    db.add(new_items)
    db.commit()
    db.refresh(new_items)
    items_inserted_record = new_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_inserted_record": items_inserted_record},
    }
    return res


async def put_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItemsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    unit_of_measure: str = raw_data.unit_of_measure
    default_tax_rate: float = raw_data.default_tax_rate
    default_purchase_rate: float = raw_data.default_purchase_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Items)
    query = query.filter(and_(models.Items.id == id))
    items_edited_record = query.first()

    if items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "description": description,
            "created_at_dt": created_at_dt,
            "unit_of_measure": unit_of_measure,
            "default_tax_rate": default_tax_rate,
            "default_purchase_rate": default_purchase_rate,
        }.items():
            setattr(items_edited_record, key, value)

        db.commit()

        db.refresh(items_edited_record)

        items_edited_record = (
            items_edited_record.to_dict()
            if hasattr(items_edited_record, "to_dict")
            else vars(items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_edited_record": items_edited_record},
    }
    return res


async def delete_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Items)
    query = query.filter(and_(models.Items.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        items_deleted = record_to_delete.to_dict()
    else:
        items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_deleted": items_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """jlTjgjB0nAQmj4dC1txM8OTR5A5smZ_nKAHqerJFZ44=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
