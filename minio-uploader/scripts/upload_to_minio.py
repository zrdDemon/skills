"""
MinIO File Uploader Script
Upload files to MinIO object storage server
"""

import os
from datetime import datetime
from minio import Minio
from typing import List, Dict, Optional


def upload_files(
    file_list: List[str],
    bucket_name: str = "ywd",
    folder_name = "zrd",
    endpoint: str = "http://42.194.163.46:9007",
    access_key: str = "minioadmin",
    secret_key: str = "minioadminzrd",
    secure: bool = False
) -> Dict:
    """
    将文件列表上传到 MinIO 存储桶

    参数:
        file_list (List[str]): 要上传的本地文件路径列表
        bucket_name (str): MinIO 的 bucket 名称，默认为 'ywd'
        endpoint (str): MinIO 服务地址（含协议和端口），默认为内部服务器
        access_key (str): Access Key，默认为 'minioadmin'
        secret_key (str): Secret Key，默认为 'minioadminzrd'
        secure (bool): 是否使用 HTTPS，默认为 False

    返回:
        Dict: 包含上传结果的字典
            {
                "success_count": int,  # 成功上传的文件数
                "failed_count": int,   # 上传失败的文件数
                "files": List[Dict]    # 每个文件的详细结果
            }
    """
    # 初始化 MinIO 客户端
    endpoint_without_protocol = endpoint.replace("http://", "").replace("https://", "")
    client = Minio(
        endpoint_without_protocol,
        access_key=access_key,
        secret_key=secret_key,
        secure=secure
    )

    # 确保存储桶存在
    if not client.bucket_exists(bucket_name):
        try:
            client.make_bucket(bucket_name)
        except Exception as e:
            return {
                "success_count": 0,
                "failed_count": len(file_list),
                "files": [
                    {
                        "file": f,
                        "status": "failed",
                        "reason": f"Cannot create bucket: {str(e)}"
                    } for f in file_list
                ]
            }

    results = []
    success_count = 0
    failed_count = 0

    for file_path in file_list:
        # 检查文件是否存在
        if not os.path.exists(file_path):
            results.append({
                "file": file_path,
                "status": "failed",
                "reason": "file not found"
            })
            failed_count += 1
            continue

        try:
            # 获取文件名
            original_filename = os.path.basename(file_path)
            name_part, extension = os.path.splitext(original_filename)
            
            # 生成带时间戳的新文件名（格式：原文件名-时间戳.扩展名）
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            filename = f"{folder_name}/{name_part}-{timestamp}{extension}"
                        # 根据文件扩展名确定 Content-Type
            content_type = get_content_type(filename)
            # 上传文件
            client.fput_object(bucket_name, filename, file_path, content_type=content_type)

            # 构建访问 URL
            url = f"{endpoint}/{bucket_name}/{filename}"
            results.append({
                "file": file_path,
                "status": "success",
                "filename": filename,
                "url": url
            })
            success_count += 1

        except Exception as e:
            results.append({
                "file": file_path,
                "status": "failed",
                "reason": str(e)
            })
            failed_count += 1

    return {
        "success_count": success_count,
        "failed_count": failed_count,
        "files": results
    }

def get_content_type(filename):
    """根据文件扩展名返回对应的 Content-Type"""
    ext = os.path.splitext(filename)[1].lower()
    content_types = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.bmp': 'image/bmp',
        '.webp': 'image/webp',
        '.svg': 'image/svg+xml',
        '.tiff': 'image/tiff',
        '.ico': 'image/x-icon',
        '.pdf': 'application/pdf',
        '.txt': 'text/plain',
        '.html': 'text/html',
        '.css': 'text/css',
        '.js': 'application/javascript',
        '.json': 'application/json',
        '.xml': 'application/xml',
        '.csv': 'text/csv'
    }
    return content_types.get(ext, 'application/octet-stream')  # 默认为二进制流


def main():
    """命令行入口函数"""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python upload_to_minio.py <file1> [file2] [file3] ...")
        print("Example: python upload_to_minio.py /path/to/file.pdf /path/to/image.jpg")
        sys.exit(1)

    file_list = sys.argv[1:]
    results = upload_files(file_list)

    print(f"\n上传结果: 成功 {results['success_count']}, 失败 {results['failed_count']}")
    print("-" * 50)

    for file_result in results["files"]:
        if file_result["status"] == "success":
            print(f"[SUCCESS] {file_result['file']}")
            print(f"   URL: {file_result['url']}")
        else:
            print(f"[FAILED] {file_result['file']}")
            print(f"   Reason: {file_result['reason']}")

    return 0 if results["failed_count"] == 0 else 1


if __name__ == "__main__":
    exit(main())
