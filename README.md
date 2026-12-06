# ReVive — S3 Object Version Recovery & Protection System

**Recover accidentally overwritten or deleted Amazon S3 objects using their previous versions.**

## What is ReVive?

ReVive is a Python-based AWS project that helps recover files stored in Amazon S3 when they are accidentally modified or deleted.

It uses **Amazon S3 Versioning** to maintain object history. Instead of losing the original file, users can view previous versions, select the required one, and restore its content as a new current version.

## The Problem

Accidentally overwriting or deleting an important S3 object can result in data loss or incorrect file content. Finding and recovering the correct version manually can also be difficult.

## How ReVive Works

1. Enables and checks S3 bucket versioning.
2. Lists the available versions and delete markers for an object.
3. Allows the user to select a previous version.
4. Retrieves the selected version.
5. Restores its content as a new current version of the object.

## Key Features

- View S3 object version history
- Identify deleted objects using delete markers
- Recover a selected historical version
- Restore recovered content without permanently replacing the historical version
- Unit tests using mocked AWS interactions

## Technology Stack

- Python
- Boto3
- Amazon S3
- AWS CLI
- IAM
- Pytest

## Project Status

The core implementation is complete.

- 5 unit tests passed
- Live AWS testing completed for version history, deletion, and recovery
- AWS resources created for testing have been cleaned up

> **Note:** The AWS bucket and IAM resources used during testing have been deleted. To run live AWS tests, configure your own AWS credentials, IAM permissions, and versioned S3 bucket.

