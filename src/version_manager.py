from src.s3_client import get_s3_client


def list_object_versions(bucket_name, object_key):
    """
    Retrieve all available versions of an S3 object.
    """

    s3 = get_s3_client()

    paginator = s3.get_paginator("list_object_versions")

    versions_found = []

    for page in paginator.paginate(
        Bucket=bucket_name,
        Prefix=object_key
    ):
        for version in page.get("Versions", []):
            if version["Key"] == object_key:
                versions_found.append({
                    "VersionId": version["VersionId"],
                    "LastModified": version["LastModified"],
                    "IsLatest": version["IsLatest"],
                    "Size": version["Size"],
                    "Type": "Object Version"
                })

        for marker in page.get("DeleteMarkers", []):
            if marker["Key"] == object_key:
                versions_found.append({
                    "VersionId": marker["VersionId"],
                    "LastModified": marker["LastModified"],
                    "IsLatest": marker["IsLatest"],
                    "Size": None,
                    "Type": "Delete Marker"
                })

    return sorted(
        versions_found,
        key=lambda item: item["LastModified"],
        reverse=True
    )


def display_versions(bucket_name, object_key):
    """Display the version history of an S3 object."""

    versions = list_object_versions(bucket_name, object_key)

    if not versions:
        print("[INFO] No versions found.")
        return

    print(f"\nVersion History: {object_key}")
    print("-" * 75)

    for index, version in enumerate(versions, start=1):
        status = "LATEST" if version["IsLatest"] else "PREVIOUS"

        print(f"\nVersion {index}")
        print(f"Version ID : {version['VersionId']}")
        print(f"Date       : {version['LastModified']}")
        print(f"Size       : {version['Size']}")
        print(f"Type       : {version['Type']}")
        print(f"Status     : {status}")
