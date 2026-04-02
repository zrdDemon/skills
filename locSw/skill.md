---
name: locSw
description: Get Swagger API documentation information. Search for API endpoints by keyword, list all endpoints by module, and get detailed request/response parameters. Supports filtering by HTTP method.
---

# locSw - Swagger API Documentation Tool

## Quick Start

```bash
# Search for endpoints by keyword
@locSw <module> <keyword> [method]

# List all endpoints in a module
@locSw <module> --list [path-prefix]
```

## Usage Patterns

### Search Specific Endpoint

```bash
@locSw digital asset-audit
@locSw wood user get
@locSw digital objection put
```

### List All Endpoints

```bash
@locSw digital --list
@locSw digital --list /damp-app-api
```

## Supported HTTP Methods

- `get` - GET requests
- `post` - POST requests
- `put` - PUT requests
- `delete` - DELETE requests
- `patch` - PATCH requests

## Supported Module Types

- `digital` - Digital asset module
- `wood` - Wood industry module
- `cultural` - Cultural module

## Output Format

### Search Result

```markdown
**接口地址**: `/admin-api/digital/asset-audit/page`
**请求方式**: `POST`
**接口名称**: `获取资产审核分页`

**请求参数**:
| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema |
| -------- | -------- | -------- | -------- | -------- | ------ |
...
```

### List Result

```markdown
## 所有 API 接口列表
| 接口 URL | 请求方式 | 接口描述 |
| ------- | -------- | -------- |
| `/admin-api/digital/asset/page` | `POST` | 获取资产分页 |
...
```

## Notes

1. Default API endpoint: `https://www.whhnhy.com:38866` or `http://127.0.0.1:48080`
2. Search supports fuzzy matching on path, operation name, and operationId
3. API documentation format based on OpenAPI 3.0 specification

## Files

- `skill.py` - Main implementation
