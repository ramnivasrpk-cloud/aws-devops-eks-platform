
import boto3
import uuid
from app.config import AWS_REGION, S3_BUCKET

s3 = boto3.client("s3", region_name=AWS_REGION)

def create_upload_url(filename, content_type):
    key = f"uploads/{uuid.uuid4()}-{filename}"

    url = s3.generate_presigned_url(
        "put_object",
        Params={
            "Bucket": S3_BUCKET,
            "Key": key,
            "ContentType": content_type
        },
        ExpiresIn=600
    )

    return {"upload_url": url, "object_key": key}

def create_download_url(key):
    return s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": S3_BUCKET, "Key": key},
        ExpiresIn=3600
    )

