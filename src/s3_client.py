
import boto3

AWS_REGION = "us-east-1"
AWS_PROFILE = "revive"


def get_s3_client():
    """Create an authenticated S3 client."""

    session = boto3.Session(
        profile_name=AWS_PROFILE,
        region_name=AWS_REGION
    )

    return session.client("s3")


def verify_bucket_access(bucket_name):
    """Verify access to the ReVive bucket."""

    s3 = get_s3_client()

    response = s3.head_bucket(Bucket=bucket_name)

    return response["ResponseMetadata"]["HTTPStatusCode"] == 200


def check_bucket_versioning(bucket_name):
    """Check S3 bucket versioning status."""

    s3 = get_s3_client()

    response = s3.get_bucket_versioning(Bucket=bucket_name)

    return response.get("Status", "Disabled")
