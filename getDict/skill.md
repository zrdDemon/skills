---
name: getDict
description: Query system dictionary data from Dameng database (DAM_CLOUD.SYSTEM_DICT_DATA and SYSTEM_DICT_TYPE tables). Outputs formatted results with support for filtering, file export, and Showdoc upload.
---

# getDict - System Dictionary Data Query

## Quick Start

```python
from query_dict import query_dict_data, format_to_markdown
import dmPython

# Connect to database
conn = dmPython.connect(user='DAM_CLOUD', password='DAM_CLOUD', server='192.168.0.22', port=5555)

# Query all dictionary data
results = query_dict_data(conn)

# Format as markdown
markdown = format_to_markdown(results)
print(markdown)
```

## Usage Patterns

### Query All Dictionaries

```bash
python query_dict.py
```

### Query Specific Dictionary Type

```python
results = query_dict_data(conn, dict_type_filter='DRM_TRADE_STATUS')
```

### Save to Local File

```python
from query_dict import save_to_local_file, format_to_markdown

results = query_dict_data(conn)
markdown = format_to_markdown(results)
save_to_local_file(markdown, 'custom_name.md')
```

### Upload to Showdoc

```python
from showdoc import save_to_showdoc

save_to_showdoc(category='大模型/资料', title='系统字典数据', content=markdown)
```

## Database Connection

Default connection parameters:
- **Host**: `192.168.0.22`
- **Port**: `5555`
- **User**: `DAM_CLOUD`
- **Password**: `DAM_CLOUD`

## Output Format

```
| 字典名称（字典编码） | 字典值 |
|------|------|
| 交易状态（DRM_TRADE_STATUS） | 待交易（0）, 交易中（1）, 已成交（2）, 已取消（3） |
```

## Requirements

```bash
pip install dmPython
```

## Files

- `query_dict.py` - Main query logic
- `showdoc.py` - Showdoc upload utility (in parent utils directory)
