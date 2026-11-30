import boto3
from src.config import get_settings

def _kwargs():
    s = get_settings()
    args = {
        "region_name": s.aws_region,
        "aws_access_key_id": s.aws_access_key_id,
        "aws_secret_access_key": s.aws_secret_access_key,
    }
    if s.aws_endpoint_url:
        args["endpoint_url"] = s.aws_endpoint_url
    return args

def s3_client():
    return boto3.client("s3", **_kwargs())

def dynamodb_table():
    s = get_settings()
    return boto3.resource("dynamodb", **_kwargs()).Table(s.dynamodb_table)
