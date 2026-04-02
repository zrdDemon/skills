# MinIO Uploader Skill

## 概述

这是一个用于将文件上传到 MinIO 对象存储服务器的 Claude skill。

## 功能

- 支持单文件或批量文件上传
- 自动创建存储桶（如不存在）
- 生成可访问的文件 URL
- 完善的错误处理
- 内置默认配置（可自定义）

## 使用方法

### 在 Claude Code 中使用

当需要上传文件到 MinIO 时，直接告诉 Claude：

```
请将 /path/to/file.pdf 上传到 MinIO
```

或批量上传：

```
上传这些文件到 MinIO: file1.pdf, file2.jpg, file3.png
```

### 直接运行脚本

```bash
# 单文件上传
python scripts/upload_to_minio.py /path/to/file.pdf

# 批量上传
python scripts/upload_to_minio.py file1.pdf file2.jpg file3.png
```

### 在 Python 代码中使用

```python
from scripts.upload_to_minio import upload_files

# 使用默认配置
results = upload_files(["/path/to/file.pdf"])

# 自定义配置
results = upload_files(
    file_list=["/path/to/file.pdf"],
    bucket_name="my-bucket",
    endpoint="http://my-minio-server:9000",
    access_key="my-key",
    secret_key="my-secret"
)

print(results["files"][0]["url"])
```

## 默认配置

- **Endpoint**: `http://42.194.163.46:9007`
- **Access Key**: `minioadmin`
- **Secret Key**: `minioadminzrd`
- **Bucket**: `ywd`

## 依赖

需要安装 MinIO Python 客户端：

```bash
pip install minio
```

## 打包 Skill

要打包此 skill 以便分享：

```bash
cd C:\Users\Administrator\.claude\skills
python -m zipfile -c minio-uploader.skill minio-uploader/
```

这将创建 `minio-uploader.skill` 文件，可以导入到 Claude Code 中。
