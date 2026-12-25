import uuid

from fastapi import Request

from app.core.exceptions import ResourceNotFoundException


def get_client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for")
    client_ip = (
        forwarded.split(",")[0].strip()
        if forwarded
        else (request.client.host if request.client else "unknown")
    )

    return client_ip


def validate_resource_ownership(
    current_user_id: uuid.UUID, resource_user_id: uuid.UUID
):
    if current_user_id != resource_user_id:
        raise ResourceNotFoundException()
