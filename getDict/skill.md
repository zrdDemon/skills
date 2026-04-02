---
name: getDict
description: 查询系统字典数据。从达梦数据库 DAM_CLOUD.SYSTEM_DICT_DATA 和 SYSTEM_DICT_TYPE 表查询字典数据，并按"字典名称（字典编码）| 字典值1（值编码1）, 字典值2（值编码2）"格式输出。支持过滤特定字典类型、保存到本地文件或上传到 Showdoc。
---

# getDict - System Dictionary Data Query

## Purpose
Query system dictionary data from DAM_CLOUD.SYSTEM_DICT_DATA and SYSTEM_DICT_TYPE tables, and output in formatted structure.

## Usage
Invoke this skill to query dictionary data from the database. Results are displayed in console and optionally saved to file or uploaded to Showdoc.

## Required Parameters
None - queries all active dictionary data by default

## Optional Parameters
- `filter`: Filter by dictionary type code (e.g., "DRM_TRADE_STATUS")
- `output`: Output format - "console" (default), "file", or "showdoc"
- `filename`: Custom filename when saving to file (default: auto-generated timestamp)

## Database Connection
Uses DM (达梦) database connection:
- Host: 192.168.0.22
- Port: 5555
- User: DAM_CLOUD
- Database: DAM_CLOUD

## Output Format
```
字典名称（字典编码）| 字典值1（值编码1）, 字典值2（值编码2）
```

## Example Usage

### Query all dictionaries
```
Query all system dictionaries
```

### Query specific dictionary type
```
Query dictionary for DRM_TRADE_STATUS
```

### Query and save to file
```
Query all dictionaries and save to file
```

### Query and upload to Showdoc
```
Query all dictionaries and upload to Showdoc
```

## Output Example

| 字典名称（字典编码） | 字典值 |
|------|------|
| 交易状态（DRM_TRADE_STATUS） | 待交易（0）, 交易中（1）, 已成交（2）, 已取消（3） |
| 审核状态（DRM_AUDIT_STATUS） | 待审核（0）, 审核通过（1）, 审核拒绝（2） |

**共 2 个字典类型**

## Dependencies
- dmPython (DM database driver)
- Python utils: showdoc.py for uploading to Showdoc
