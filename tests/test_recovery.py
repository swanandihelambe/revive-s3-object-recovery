from src.version_manager import list_object_versions
from src.recovery import restore_object_version

BUCKET_NAME = "revive-object-recovery-uniqueid"
OBJECT_KEY = "monthly_report.txt"


def main():
    print("\nReVive - Object Recovery Utility")
    print("=" * 45)

    try:
        versions = list_object_versions(
            BUCKET_NAME,
            OBJECT_KEY
        )

        candidates = [
            version for version in versions
            if version["Type"] == "Object Version"
            and not version["IsLatest"]
        ]

        if not candidates:
            print("[INFO] No previous object versions available.")
            return

        print("\nAvailable versions for recovery:")

        for index, version in enumerate(candidates, start=1):
            print(f"\n{index}. Version ID: {version['VersionId']}")
            print(f"   Last Modified: {version['LastModified']}")
            print(f"   Size: {version['Size']} bytes")

        choice = int(input("\nSelect version number to recover: "))

        if choice < 1 or choice > len(candidates):
            print("[ERROR] Invalid selection.")
            return

        selected = candidates[choice - 1]

        print("\n" + "=" * 45)
        print("RECOVERY CONFIRMATION")
        print("=" * 45)

        print(f"Object Key : {OBJECT_KEY}")
        print(f"Version ID : {selected['VersionId']}")
        print(f"Modified   : {selected['LastModified']}")
        print(f"Size       : {selected['Size']} bytes")

        confirmation = input(
            "\nAre you sure you want to restore this version? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("[INFO] Recovery cancelled by user.")
            return

        restore_object_version(
            BUCKET_NAME,
            OBJECT_KEY,
            selected["VersionId"]
        )

    except ValueError:
        print("[ERROR] Please enter a valid number.")

    except Exception as error:
        print(f"[ERROR] {type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
