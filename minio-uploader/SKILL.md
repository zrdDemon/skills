---
name: minio-uploader
description: Upload files to MinIO object storage server. Use this skill when users need to upload local files to MinIO, whether single or multiple files. Supports batch uploads, custom bucket names, and generates accessible URLs for uploaded files.
---

# MinIO File Uploader

## Quick Start

Upload single or multiple files to MinIO storage:

```python
from scripts.upload_to_minio import upload_files

results = upload_files([
    "/path/to/file1.pdf",
    "/path/to/file2.jpg"
])
```

## Default Configuration

Default MinIO settings (hardcoded for convenience):
- **Endpoint**: `http://42.194.163.46:9007`
- **Access Key**: `minioadmin`
- **Secret Key**: `minioadminzrd`
- **Bucket**: `ywd`

## Usage Patterns

### Single File Upload

```python
from scripts.upload_to_minio import upload_files

result = upload_files(["/path/to/file.pdf"])
print(result["files"][0]["url"])  # Get the file URL
```

### Batch Upload

```python
from scripts.upload_to_minio import upload_files

results = upload_files([
    "doc1.pdf",
    "doc2.pdf",
    "image.png"
])
print(f"Success: {results['success_count']}, Failed: {results['failed_count']}")
```

### Custom Configuration

Pass custom connection settings:

```python
from scripts.upload_to_minio import upload_files

results = upload_files(
    file_list=["/path/to/file.pdf"],
    bucket_name="custom-bucket",
    endpoint="http://custom-minio:9000",
    access_key="custom-key",
    secret_key="custom-secret"
)
```

## Return Format

```python
{
    "success_count": 2,
    "failed_count": 1,
    "files": [
        {
            "file": "/path/to/file1.pdf",
            "status": "success",
            "url": "http://42.194.163.46:9007/bucket/file1.pdf"
        },
        {
            "file": "/path/to/missing.pdf",
            "status": "failed",
            "reason": "file not found"
        }
    ]
}
```

## Error Handling

The script handles:
- Missing files (continues with remaining files)
- Network/connection errors
- Authentication failures
- Bucket existence (creates bucket if needed)

## Requirements

Install the MinIO Python client:

```bash
pip install minio
```
