
from datetime import datetime, timezone

import src.version_manager as version_manager


class MockPaginator:

    def paginate(self, **kwargs):
        return [{
            "Versions": [
                {
                    "Key": "monthly_report.txt",
                    "VersionId": "version-old",
                    "LastModified": datetime(
                        2026, 11, 22, 18, 0,
                        tzinfo=timezone.utc
                    ),
                    "IsLatest": False,
                    "Size": 77
                },
                {
                    "Key": "monthly_report.txt",
                    "VersionId": "version-new",
                    "LastModified": datetime(
                        2026, 11, 22, 19, 0,
                        tzinfo=timezone.utc
                    ),
                    "IsLatest": True,
                    "Size": 76
                },
                {
                    "Key": "another_file.txt",
                    "VersionId": "other-version",
                    "LastModified": datetime.now(timezone.utc),
                    "IsLatest": True,
                    "Size": 50
                }
            ],
            "DeleteMarkers": [
                {
                    "Key": "monthly_report.txt",
                    "VersionId": "delete-marker-1",
                    "LastModified": datetime(
                        2026, 11, 22, 20, 0,
                        tzinfo=timezone.utc
                    ),
                    "IsLatest": False
                }
            ]
        }]


class MockS3Client:

    def get_paginator(self, operation):
        assert operation == "list_object_versions"
        return MockPaginator()


def test_version_history(monkeypatch):

    monkeypatch.setattr(
        version_manager,
        "get_s3_client",
        lambda: MockS3Client()
    )

    versions = version_manager.list_object_versions(
        "test-bucket",
        "monthly_report.txt"
    )

    assert len(versions) == 3

    assert versions[0]["VersionId"] == "delete-marker-1"

    assert versions[1]["VersionId"] == "version-new"

    assert versions[2]["VersionId"] == "version-old"

    assert versions[0]["Type"] == "Delete Marker"

    assert versions[1]["IsLatest"] is True


def test_empty_version_history(monkeypatch):

    class EmptyPaginator:

        def paginate(self, **kwargs):
            return [{
                "Versions": [],
                "DeleteMarkers": []
            }]

    class EmptyS3Client:

        def get_paginator(self, operation):
            return EmptyPaginator()

    monkeypatch.setattr(
        version_manager,
        "get_s3_client",
        lambda: EmptyS3Client()
    )

    versions = version_manager.list_object_versions(
        "test-bucket",
        "missing_file.txt"
    )

    assert versions == []


def test_delete_marker_identification(monkeypatch):

    class DeleteMarkerPaginator:

        def paginate(self, **kwargs):
            return [{
                "Versions": [],
                "DeleteMarkers": [
                    {
                        "Key": "monthly_report.txt",
                        "VersionId": "delete-123",
                        "LastModified": datetime.now(timezone.utc),
                        "IsLatest": True
                    }
                ]
            }]

    class DeleteMarkerS3Client:

        def get_paginator(self, operation):
            return DeleteMarkerPaginator()

    monkeypatch.setattr(
        version_manager,
        "get_s3_client",
        lambda: DeleteMarkerS3Client()
    )

    versions = version_manager.list_object_versions(
        "test-bucket",
        "monthly_report.txt"
    )

    assert len(versions) == 1
    assert versions[0]["VersionId"] == "delete-123"
    assert versions[0]["Type"] == "Delete Marker"
    assert versions[0]["IsLatest"] is True
