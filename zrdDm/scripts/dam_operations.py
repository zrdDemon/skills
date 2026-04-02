"""
达梦数据库操作工具集
Dameng Database Operations Toolkit

功能：
1. 导出表结构（INFRA_开头）到 Markdown
2. 生成建表/新增字段 SQL
3. 执行 SQL（禁止 DELETE/DROP）
"""

import re
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime


# 默认数据库连接配置
DEFAULT_CONFIG = {
    "user": "DAM_CLOUD",
    "password": "DAM_CLOUD",
    "host": "192.168.0.22",
    "port": 5555,
}

# 公共字段定义
COMMON_FIELDS = """
    ID BIGINT IDENTITY(1,1) NOT NULL,
    CREATE_BY VARCHAR(50),
    CREATE_TIME DATETIME,
    UPDATE_BY VARCHAR(50),
    UPDATE_TIME DATETIME,
    REMARK VARCHAR(500),
    DEL_FLAG CHAR(1) DEFAULT '0'
"""


def check_sql_safety(sql: str) -> Dict[str, Any]:
    """
    检查 SQL 语句的安全性，禁止 DELETE 和 DROP 操作

    参数:
        sql (str): 要检查的 SQL 语句

    返回:
        Dict: {
            "safe": bool,           # 是否安全
            "reason": str|None      # 不安全的原因
        }
    """
    if not sql or not isinstance(sql, str):
        return {"safe": False, "reason": "SQL 语句为空或格式错误"}

    # 转换为大写进行检查
    sql_upper = sql.upper().strip()

    # 检查危险关键字
    dangerous_patterns = [
        r'\bDELETE\b',
        r'\bDROP\b',
    ]

    for pattern in dangerous_patterns:
        if re.search(pattern, sql_upper):
            match = re.search(pattern, sql_upper)
            keyword = match.group() if match else "UNKNOWN"
            return {
                "safe": False,
                "reason": f"禁止执行 {keyword} 操作，出于安全考虑，此操作已被屏蔽"
            }

    return {"safe": True, "reason": None}


def execute_sql(
    sql: str,
    user: str = None,
    password: str = None,
    host: str = None,
    port: int = None,
    auto_commit: bool = True
) -> Any:
    """
    执行 SQL 语句

    参数:
        sql (str): 要执行的 SQL 语句
        user (str): 数据库用户名
        password (str): 数据库密码
        host (str): 数据库主机
        port (int): 数据库端口
        auto_commit (bool): 是否自动提交

    返回:
        SELECT: 返回查询结果列表
        INSERT/UPDATE: 返回 {"success": bool, "affected_rows": int}
        错误: 返回 {"success": False, "error": str}
    """
    # 安全检查
    safety_check = check_sql_safety(sql)
    if not safety_check["safe"]:
        return {
            "success": False,
            "error": safety_check["reason"]
        }

    # 构建连接配置
    config = DEFAULT_CONFIG.copy()
    if user:
        config["user"] = user
    if password:
        config["password"] = password
    if host:
        config["host"] = host
    if port:
        config["port"] = port

    # 导入 dmPython
    try:
        import dmPython
    except ImportError:
        return {
            "success": False,
            "error": "dmPython 模块未安装，请运行: pip install dmPython"
        }

    conn = None
    cursor = None

    try:
        conn = dmPython.connect(**config)
        cursor = conn.cursor()
        cursor.execute(sql)

        sql_upper = sql.upper().strip()
        is_select = sql_upper.startswith("SELECT")

        if is_select:
            results = cursor.fetchall()
            return results
        else:
            if auto_commit:
                conn.commit()
            affected_rows = cursor.rowcount
            return {
                "success": True,
                "affected_rows": affected_rows,
                "message": "操作执行成功"
            }

    except Exception as e:
        if conn and auto_commit:
            try:
                conn.rollback()
            except:
                pass
        return {
            "success": False,
            "error": f"数据库错误: {str(e)}"
        }

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def export_table_structures(
    schema: str = "DAM_CLOUD",
    table_prefix: str = "INFRA_",
    output_file: str = None
) -> str:
    """
    导出表结构到 Markdown 格式

    参数:
        schema (str): 数据库模式名
        table_prefix (str): 表名前缀
        output_file (str): 输出文件路径，若为 None 则自动生成（格式：库名+表前缀+年月日时分秒.md）

    返回:
        str: Markdown 格式的表结构文档
    """
    # 如果未指定输出文件，自动生成文件名
    if output_file is None:
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        # 移除前缀中的下划线等特殊字符，用于文件名
        prefix_clean = table_prefix.replace('_', '').replace('%', '')
        output_file = f"{schema}_{prefix_clean}_{timestamp}.md"
    # 使用达梦数据库的系统表查询
    sql_tables = f"""
    SELECT TABLE_NAME, COMMENTS AS TABLE_COMMENT
    FROM ALL_TAB_COMMENTS
    WHERE OWNER = '{schema}'
    AND TABLE_NAME LIKE '{table_prefix}%'
    ORDER BY TABLE_NAME
    """

    tables_result = execute_sql(sql_tables)

    if isinstance(tables_result, dict) and not tables_result.get("success"):
        return f"错误: {tables_result.get('error')}"

    if not tables_result:
        return f"未找到匹配的表 (模式: {schema}, 前缀: {table_prefix})"

    # 构建 Markdown 内容
    md_content = f"# {schema} 表结构文档\n\n"
    md_content += f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    md_content += f"表名前缀: `{table_prefix}`\n\n"
    md_content += "---\n\n"

    for table_row in tables_result:
        table_name = table_row[0]
        table_comment = table_row[1] if len(table_row) > 1 else ""

        md_content += f"## {table_name}\n\n"
        if table_comment:
            md_content += f"**备注**: {table_comment}\n\n"

        # 使用达梦数据库的系统表查询字段信息
        sql_columns = f"""
        SELECT
            COLUMN_NAME,
            DATA_TYPE,
            DATA_LENGTH,
            NULLABLE,
            DATA_DEFAULT
        FROM ALL_TAB_COLUMNS
        WHERE OWNER = '{schema}'
        AND TABLE_NAME = '{table_name}'
        ORDER BY COLUMN_ID
        """

        columns_result = execute_sql(sql_columns)

        # 获取字段注释
        sql_comments = f"""
        SELECT COLUMN_NAME, COMMENTS
        FROM ALL_COL_COMMENTS
        WHERE OWNER = '{schema}'
        AND TABLE_NAME = '{table_name}'
        """

        comments_result = execute_sql(sql_comments)

        # 构建字段注释字典
        comments_dict = {}
        if isinstance(comments_result, list):
            for comment_row in comments_result:
                if len(comment_row) >= 2:
                    comments_dict[comment_row[0]] = comment_row[1]

        if isinstance(columns_result, dict) and not columns_result.get("success"):
            md_content += f"错误: {columns_result.get('error')}\n\n"
            continue

        if columns_result:
            md_content += "| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |\n"
            md_content += "|--------|----------|------|------|--------|------|\n"

            for col in columns_result:
                # 由于使用 SELECT COLUMN_NAME, DATA_TYPE, DATA_LENGTH, NULLABLE, DATA_DEFAULT
                # 返回的列顺序是: 0=COLUMN_NAME, 1=DATA_TYPE, 2=DATA_LENGTH, 3=NULLABLE, 4=DATA_DEFAULT
                col_name = col[0] if len(col) > 0 else ""
                data_type = col[1] if len(col) > 1 else ""
                data_length = str(col[2]) if len(col) > 2 and col[2] else ""
                nullable = col[3] if len(col) > 3 else ""
                default_val = str(col[4]) if len(col) > 4 and col[4] else ""

                # 从注释字典中获取备注
                comment = comments_dict.get(col_name, "")

                md_content += f"| {col_name} | {data_type} | {data_length} | {nullable} | {default_val} | {comment} |\n"

        md_content += "\n---\n\n"

    # 写入文件或返回字符串
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(md_content)
        return f"表结构已导出到: {output_file}"

    return md_content


def generate_create_table_sql(
    table_name: str,
    fields: List[Dict[str, str]],
    table_comment: str = "",
    schema: str = "DAM_CLOUD"
) -> str:
    """
    生成建表 SQL 语句

    参数:
        table_name (str): 表名（大写）
        fields (List[Dict]): 字段列表，每个字段包含 name, type, length, nullable, comment
        table_comment (str): 表备注
        schema (str): 数据库模式名

    返回:
        str: 建表 SQL 语句
    """
    table_name = table_name.upper()

    sql_lines = []
    sql_lines.append(f'CREATE TABLE "{schema}"."{table_name}" (')
    sql_lines.append(COMMON_FIELDS.strip())

    for field in fields:
        field_name = field.get("name", "").upper()
        field_type = field.get("type", "VARCHAR").upper()
        field_length = field.get("length", "")
        nullable = field.get("nullable", "Y").upper()
        comment = field.get("comment", "")

        # 构建字段定义
        if field_length and field_type in ["VARCHAR", "CHAR", "VARCHAR2"]:
            field_def = f'    "{field_name}" {field_type}({field_length})'
        else:
            field_def = f'    "{field_name}" {field_type}'

        if nullable == "N":
            field_def += " NOT NULL"

        sql_lines.append(field_def)

        # 添加字段注释
        if comment:
            sql_lines.append(f"COMMENT ON COLUMN \"{schema}\".\"{table_name}\".\"{field_name}\" IS '{comment}';")

    sql_lines.append(f');\n')

    # 添加表注释
    if table_comment:
        sql_lines.append(f"COMMENT ON TABLE \"{schema}\".\"{table_name}\" IS '{table_comment}';")

    # 添加主键约束
    sql_lines.append(f"ALTER TABLE \"{schema}\".\"{table_name}\" ADD PRIMARY KEY (\"ID\");")

    return '\n'.join(sql_lines)


def generate_alter_table_sql(
    table_name: str,
    fields: List[Dict[str, str]],
    schema: str = "DAM_CLOUD"
) -> List[str]:
    """
    生成新增字段的 ALTER TABLE SQL 语句

    参数:
        table_name (str): 表名
        fields (List[Dict]): 要新增的字段列表
        schema (str): 数据库模式名

    返回:
        List[str]: ALTER TABLE 和 COMMENT 语句列表
    """
    table_name = table_name.upper()
    sql_statements = []

    for field in fields:
        field_name = field.get("name", "").upper()
        field_type = field.get("type", "VARCHAR").upper()
        field_length = field.get("length", "")
        comment = field.get("comment", "")

        # 构建 ALTER TABLE 语句
        if field_length and field_type in ["VARCHAR", "CHAR", "VARCHAR2"]:
            alter_sql = f'ALTER TABLE "{schema}"."{table_name}" ADD COLUMN("{field_name}" {field_type}({field_length}));'
        else:
            alter_sql = f'ALTER TABLE "{schema}"."{table_name}" ADD COLUMN("{field_name}" {field_type});'

        sql_statements.append(alter_sql)

        # 添加注释
        if comment:
            comment_sql = f'COMMENT ON COLUMN "{schema}"."{table_name}"."{field_name}" IS \'{comment}\';'
            sql_statements.append(comment_sql)

    return sql_statements


def parse_field_description(description: str) -> List[Dict[str, str]]:
    """
    解析字段描述为字段列表

    支持格式：
    - 字段名 类型(长度) [NOT NULL] [备注]
    - 多行用逗号或换行分隔

    参数:
        description (str): 字段描述

    返回:
        List[Dict]: 字段列表
    """
    fields = []
    lines = description.replace('，', ',').split('\n')

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # 解析单行描述
        # 格式: 字段名 类型(长度) [备注]
        parts = line.split()
        if len(parts) < 2:
            continue

        field_info = {
            "name": parts[0],
            "type": "VARCHAR",
            "length": "",
            "nullable": "Y",
            "comment": ""
        }

        # 解析类型
        type_part = parts[1]
        if '(' in type_part:
            type_match = re.match(r'(\w+)\((\d+)\)', type_part)
            if type_match:
                field_info["type"] = type_match.group(1).upper()
                field_info["length"] = type_match.group(2)
        else:
            field_info["type"] = type_part.upper()

        # 解析备注（剩余部分）
        if len(parts) > 2:
            field_info["comment"] = ' '.join(parts[2:])

        fields.append(field_info)

    return fields


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 2:
        print("达梦数据库操作工具集")
        print("=" * 50)
        print("\n用法:")
        print("  python dam_operations.py export [前缀] [输出文件]")
        print("  python dam_operations.py create <表名> <字段描述>")
        print("  python dam_operations.py alter <表名> <字段描述>")
        print("  python dam_operations.py exec <SQL语句>")
        print("\n示例:")
        print("  python dam_operations.py export INFRA_ tables.md")
        print('  python dam_operations.py create TEST_TABLE "name VARCHAR(100) 姓名"')
        print('  python dam_operations.py alter TEST_TABLE "age INT 年龄"')
        print('  python dam_operations.py exec "SELECT * FROM TEST_TABLE"')
        sys.exit(1)

    command = sys.argv[1]

    if command == "export":
        # 首个参数是前缀，第二个参数是可选的输出文件
        # 支持格式: export [模式/]前缀 [输出文件]
        prefix_arg = sys.argv[2] if len(sys.argv) > 2 else "INFRA_"

        # 解析模式和前缀
        if '/' in prefix_arg:
            parts = prefix_arg.split('/')
            schema = parts[0]
            prefix = parts[1]
        else:
            schema = "DAM_CLOUD"
            prefix = prefix_arg

        output = sys.argv[3] if len(sys.argv) > 3 else None
        result = export_table_structures(schema=schema, table_prefix=prefix, output_file=output)
        print(result)

    elif command == "create":
        if len(sys.argv) < 4:
            print("错误: 请提供表名和字段描述")
            sys.exit(1)
        table_name = sys.argv[2]
        desc = sys.argv[3]
        fields = parse_field_description(desc)
        sql = generate_create_table_sql(table_name, fields)
        print(sql)

    elif command == "alter":
        if len(sys.argv) < 4:
            print("错误: 请提供表名和字段描述")
            sys.exit(1)
        table_name = sys.argv[2]
        desc = sys.argv[3]
        fields = parse_field_description(desc)
        sqls = generate_alter_table_sql(table_name, fields)
        for sql in sqls:
            print(sql)

    elif command == "exec":
        if len(sys.argv) < 3:
            print("错误: 请提供 SQL 语句")
            sys.exit(1)
        sql = sys.argv[2]
        result = execute_sql(sql)
        print(result)

    else:
        print(f"未知命令: {command}")
        sys.exit(1)


if __name__ == "__main__":
    exit(main())
