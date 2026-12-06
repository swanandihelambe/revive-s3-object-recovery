from src.s3_client import (
    verify_bucket_access,
    check_bucket_versioning
)

BUCKET_NAME = "revive-object-recovery-uniqueid"


def main():
    print("Connecting to ReVive S3...")

    try:
        accessible = verify_bucket_access(BUCKET_NAME)

        if accessible:
            print("[SUCCESS] S3 connection established.")

        versioning = check_bucket_versioning(BUCKET_NAME)

        print(f"[INFO] Bucket Versioning: {versioning}")

    except Exception as error:
        print(f"[ERROR] {type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
