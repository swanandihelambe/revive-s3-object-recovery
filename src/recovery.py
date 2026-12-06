from pathlib import Path
from src.s3_client import get_s3_client


def restore_object_version(bucket_name, object_key, version_id):
    """
    Restore a selected historical S3 object version.

    1. Retrieve the selected historical version.
    2. Save its contents locally.
    3. Upload the recovered contents as a new current version.
    """

    s3 = get_s3_client()

    print(f"\n[INFO] Recovering: {object_key}")
    print(f"[INFO] Selected Version ID: {version_id}")

    # Retrieve the selected historical version
    response = s3.get_object(
        Bucket=bucket_name,
        Key=object_key,
        VersionId=version_id
    )

    file_content = response["Body"].read()

    # Save recovered file locally
    recovered_dir = Path("recovered")
    recovered_dir.mkdir(exist_ok=True)

    recovered_path = recovered_dir / Path(object_key).name

    with open(recovered_path, "wb") as file:
        file.write(file_content)

    print(f"[SUCCESS] Local recovery: {recovered_path}")

    # Upload recovered content as a new current version
    upload_response = s3.put_object(
        Bucket=bucket_name,
        Key=object_key,
        Body=file_content
    )

    new_version_id = upload_response["VersionId"]

    print("[SUCCESS] S3 object restored.")
    print(f"[INFO] New Version ID: {new_version_id}")

    return str(recovered_path), new_version_id
