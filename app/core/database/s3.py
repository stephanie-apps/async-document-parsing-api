from contextlib import asynccontextmanager

import aioboto3

from app.core.config import settings

session = aioboto3.Session()


@asynccontextmanager
async def get_s3_client():
    async with session.client(
        "s3",
        endpoint_url=settings.s3_endpoint_url,
        aws_access_key_id=settings.s3_access_key.get_secret_value(),
        aws_secret_access_key=settings.s3_secret_key.get_secret_value(),
    ) as s3:
        yield s3


async def upload_document(key: str, data: bytes, content_type: str) -> str:
    async with get_s3_client() as s3:
        await s3.put_object(
            Bucket=settings.s3_bucket_name,
            Key=key,
            Body=data,
            ContentType=content_type,
        )
    return key


async def download_document(key: str) -> bytes:
    async with get_s3_client() as s3:
        response = await s3.get_object(
            Bucket=settings.s3_bucket_name,
            Key=key,
        )
        async with response["Body"] as stream:
            return await stream.read()
