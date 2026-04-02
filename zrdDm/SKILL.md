---
name: zrdDm
description: Dameng Database operations toolkit. Supports: (1) Export table structures to Markdown, (2) Generate CREATE/ALTER TABLE SQL with common fields, (3) Execute SQL (DELETE/DROP blocked). Default connection to DAM_CLOUD schema.
---

# 达梦数据库操作工具 (zrdDm)

达梦数据库操作工具集，提供表结构导出、SQL生成和安全执行功能。

## 默认数据库配置

- **Host**: `192.168.0.22`
- **Port**: `5555`
- **User**: `DAM_CLOUD`
- **Password**: `DAM_CLOUD`
- **Schema**: `DAM_CLOUD`

## 功能概览

### 1. 导出表结构到 Markdown

导出指定前缀的表结构（字段名、类型、长度、备注）到 Markdown 文件。

```python
from scripts.dam_operations import export_table_structures

# 导出 INFRA_ 开头的所有表
result = export_table_structures(
    schema="DAM_CLOUD",
    table_prefix="INFRA_",
    output_file="tables.md"
)
print(result)
```

### 2. 生成建表 SQL

自动包含公共字段，主键为 ID，字段名大写。

```python
from scripts.dam_operations import generate_create_table_sql

fields = [
    {"name": "user_name", "type": "VARCHAR", "length": "100", "comment": "用户名"},
    {"name": "age", "type": "INT", "comment": "年龄"}
]

sql = generate_create_table_sql(
    table_name="TEST_USER",
    fields=fields,
    table_comment="测试用户表"
)
print(sql)
```

**公共字段（自动添加）**:
- `ID BIGINT IDENTITY(1,1) NOT NULL` - 主键
- `CREATE_BY VARCHAR(50)` - 创建人
- `CREATE_TIME DATETIME` - 创建时间
- `UPDATE_BY VARCHAR(50)` - 更新人
- `UPDATE_TIME DATETIME` - 更新时间
- `REMARK VARCHAR(500)` - 备注
- `DEL_FLAG CHAR(1) DEFAULT '0'` - 删除标记

### 3. 生成新增字段 SQL

```python
from scripts.dam_operations import generate_alter_table_sql

fields = [
    {"name": "test_field", "type": "CHAR", "length": "10", "comment": "测试字段"}
]

sqls = generate_alter_table_sql(
    table_name="BLOCKCHAIN_CERT_USER_BASE",
    fields=fields
)

for sql in sqls:
    print(sql)
```

输出格式：
```sql
ALTER TABLE "DAM_CLOUD"."BLOCKCHAIN_CERT_USER_BASE" ADD COLUMN("TEST_FIELD" CHAR(10));
COMMENT ON COLUMN "DAM_CLOUD"."BLOCKCHAIN_CERT_USER_BASE"."TEST_FIELD" IS '测试字段';
```

### 4. 执行 SQL（安全限制）

```python
from scripts.dam_operations import execute_sql

# 查询
results = execute_sql("SELECT * FROM TEST_USER LIMIT 10")

# 插入
result = execute_sql("INSERT INTO TEST_USER (USER_NAME) VALUES ('张三')")

# 更新
result = execute_sql("UPDATE TEST_USER SET AGE = 25 WHERE ID = 1")
```

**安全限制**：
- ✅ 允许: SELECT, INSERT, UPDATE, CREATE, ALTER, TRUNCATE
- ❌ 禁止: DELETE, DROP（会被自动拦截）

## 建表规范

所有生成的表遵循以下规范：

1. **表名大写** - 所有表名自动转为大写
2. **主键统一** - 使用 `ID` 作为主键，类型为 `BIGINT IDENTITY(1,1)`
3. **字段大写** - 所有字段名自动转为大写
4. **公共字段** - 自动包含 CREATE_BY, CREATE_TIME, UPDATE_BY, UPDATE_TIME, REMARK, DEL_FLAG
5. **备注完整** - 表和字段都应添加注释

## 命令行使用

```bash
# 导出表结构
python scripts/dam_operations.py export INFRA_ output.md

# 生成建表SQL
python scripts/dam_operations.py create TEST_TABLE "name VARCHAR(100) 姓名"

# 生成新增字段SQL
python scripts/dam_operations.py alter TEST_TABLE "age INT 年龄"

# 执行SQL
python scripts/dam_operations.py exec "SELECT * FROM TEST_TABLE"
```

## 常见使用场景

### 场景1: 导出基础数据表结构

用户需求：导出所有 `INFRA_` 开头的表结构文档

```python
from scripts.dam_operations import export_table_structures

export_table_structures(
    schema="DAM_CLOUD",
    table_prefix="INFRA_",
    output_file="基础设施表结构.md"
)
```

### 场景2: 新建业务表

用户需求：创建一个用户信息表

```python
from scripts.dam_operations import generate_create_table_sql

fields = [
    {"name": "user_name", "type": "VARCHAR", "length": "100", "comment": "用户名"},
    {"name": "phone", "type": "VARCHAR", "length": "20", "comment": "手机号"},
    {"name": "status", "type": "INT", "comment": "状态"}
]

sql = generate_create_table_sql(
    table_name="BUSINESS_USER",
    fields=fields,
    table_comment="业务用户表"
)
```

### 场景3: 为现有表新增字段

用户需求：为区块链证书用户表增加测试字段

```python
from scripts.dam_operations import generate_alter_table_sql, execute_sql

fields = [
    {"name": "test", "type": "CHAR", "length": "10", "comment": "1221"}
]

sqls = generate_alter_table_sql(
    table_name="BLOCKCHAIN_CERT_USER_BASE",
    fields=fields
)

# 执行生成的SQL
for sql in sqls:
    result = execute_sql(sql)
    print(result)
```

### 场景4: 查询表数据

```python
from scripts.dam_operations import execute_sql

results = execute_sql("SELECT * FROM INFRA_USER WHERE DEL_FLAG = '0'")
for row in results:
    print(row)
```

## 依赖要求

```bash
pip install dmPython
```

## 返回值说明

**execute_sql 函数**:
- **SELECT 查询**: 返回列表 `[(row1), (row2), ...]`
- **INSERT/UPDATE**: 返回 `{"success": True, "affected_rows": 5, "message": "..."}`
- **错误**: 返回 `{"success": False, "error": "..."}`
