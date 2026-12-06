import io
import pytest

import src.recovery as recovery


class MockS3Client:

    def __init__(self):
        self.uploaded_content = None
        self.get_called = False

    def get_object(self, Bucket, Key, VersionId):
        self.get_called = True

        return {
            "Body": io.BytesIO(
                b"Original financial report"
            )
        }

    def put_object(self, Bucket, Key, Body):
        self.uploaded_content = Body

        return {
            "VersionId": "mock-new-version-123"
        }


def test_successful_recovery(monkeypatch, tmp_path):
    mock_s3 = MockS3Client()

    monkeypatch.setattr(
        recovery,
        "get_s3_client",
        lambda: mock_s3
    )

    monkeypatch.chdir(tmp_path)

    recovered_path, new_version = (
        recovery.restore_object_version(
            "test-bucket",
            "monthly_report.txt",
            "old-version-123"
        )
    )

    assert mock_s3.get_called is True

    assert mock_s3.uploaded_content == (
        b"Original financial report"
    )

    assert new_version == "mock-new-version-123"

    with open(recovered_path, "rb") as file:
        assert file.read() == b"Original financial report"


def test_invalid_version_id(monkeypatch):

    class InvalidVersionS3:

        def get_object(self, **kwargs):
            raise Exception("Invalid version ID")

    monkeypatch.setattr(
        recovery,
        "get_s3_client",
        lambda: InvalidVersionS3()
    )

    with pytest.raises(Exception, match="Invalid version ID"):
        recovery.restore_object_version(
            "test-bucket",
            "monthly_report.txt",
            "invalid-version"
        )
