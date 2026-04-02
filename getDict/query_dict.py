"""
查询系统字典数据
从 DAM_CLOUD.SYSTEM_DICT_DATA 和 SYSTEM_DICT_TYPE 表查询字典数据
按照"字典名称（字典编码）| 字典值1（值编码1）, 字典值2（值编码2）"格式输出
"""
import os
import sys
from collections import defaultdict
from datetime import datetime

# 添加 utils 目录到路径
skills_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
utils_dir = os.path.join(skills_dir, 'utils')
if utils_dir not in sys.path:
    sys.path.insert(0, utils_dir)

import dmPython
from showdoc import save_to_showdoc


def query_dict_data(db_conn, dict_type_filter=None):
    """
    查询系统字典数据

    Args:
        db_conn: 数据库连接对象
        dict_type_filter: 字典类型过滤条件（可选）

    Returns:
        list: 查询结果列表，每行为元组 (LABEL, VALUE, DICT_TYPE, TYPE_NAME)
    """
    cursor = db_conn.cursor()

    sql = '''
        SELECT t."LABEL", t."VALUE", t."DICT_TYPE", f.NAME
        FROM "DAM_CLOUD"."SYSTEM_DICT_DATA" t
        LEFT JOIN DAM_CLOUD.SYSTEM_DICT_TYPE f ON t.DICT_TYPE = f.TYPE
        WHERE t.STATUS = 0
          AND f.STATUS = 0
          AND t.DELETED = 0
          AND f.DELETED = 0
    '''

    params = []
    if dict_type_filter:
        sql += ' AND t.DICT_TYPE = ?'
        params.append(dict_type_filter)

    sql += ' order by f.CREATE_TIME desc '

    cursor.execute(sql, params)
    results = cursor.fetchall()
    cursor.close()

    return results


def format_to_markdown(results):
    """
    将查询结果格式化为 Markdown 表格

    格式：字典名称（字典编码）| 字典值1（值编码1）, 字典值2（值编码2）

    Args:
        results: 查询结果列表

    Returns:
        str: Markdown 格式的表格字符串
    """
    if not results:
        return "| 字典名称（字典编码） | 字典值 |\n|------|------|\n| 查询结果为空 ||"

    # 按字典类型分组
    dict_groups = defaultdict(list)
    for row in results:
        label, value, dict_type, type_name = row
        dict_groups[dict_type].append({
            'type_name': type_name,
            'label': label,
            'value': value
        })

    # 表头
    markdown = "| 字典名称（字典编码） | 字典值 |\n|------|------|\n"

    # 数据行
    for dict_type, items in dict_groups.items():
        type_name = items[0]['type_name']
        dict_header = f"{type_name}（{dict_type}）"

        # 拼接所有字典值，格式：值1（编码1）, 值2（编码2）
        value_list = [f"{item['label']}（{item['value']}）" for item in items]
        values_str = ", ".join(value_list)

        markdown += f"| {dict_header} | {values_str} |\n"

    # 统计信息
    markdown += f"\n**共 {len(dict_groups)} 个字典类型**"

    return markdown


def print_results(results):
    """
    格式化输出查询结果到控制台

    Args:
        results: 查询结果列表
    """
    if not results:
        print("查询结果为空")
        return

    # 按字典类型分组
    dict_groups = defaultdict(list)
    for row in results:
        label, value, dict_type, type_name = row
        dict_groups[dict_type].append({
            'type_name': type_name,
            'label': label,
            'value': value
        })

    # 打印分隔线
    print("=" * 100)
    print(f"{'字典名称（字典编码）':<50} {'字典值'}")
    print("=" * 100)

    # 打印数据
    for dict_type, items in dict_groups.items():
        type_name = items[0]['type_name']
        dict_header = f"{type_name}（{dict_type}）"

        # 拼接所有字典值
        value_list = [f"{item['label']}（{item['value']}）" for item in items]
        values_str = ", ".join(value_list)

        print(f"{dict_header:<50} {values_str}")

    print("=" * 100)
    print(f"共 {len(dict_groups)} 个字典类型")


def save_to_local_file(markdown_content, filename=None):
    """
    保存 Markdown 内容到本地文件

    Args:
        markdown_content: Markdown 格式的内容
        filename: 文件名（可选），默认保存到 getDict 技能目录的 dict.md

    Returns:
        str: 保存的文件路径，失败返回 None
    """
    if filename is None:
        filename = 'dict.md'

    # 确保 .md 后缀
    if not filename.endswith('.md'):
        filename += '.md'

    # 使用 getDict 技能目录作为保存位置
    skill_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(skill_dir, filename)

    # 删除旧的 dict.md 文件（如果存在）
    if os.path.exists(filepath):
        try:
            os.remove(filepath)
            print(f"已删除旧文件: {filepath}")
        except Exception as e:
            print(f"删除旧文件失败: {e}")
            # 删除失败时尝试强制删除（适用于文件被占用的情况）
            try:
                import stat
                os.chmod(filepath, stat.S_IWRITE)
                os.remove(filepath)
                print(f"强制删除旧文件成功: {filepath}")
            except Exception as e2:
                print(f"强制删除旧文件失败: {e2}")
                return None

    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        print(f"文件已保存到: {filepath}")
        return filepath
    except Exception as e:
        print(f"保存文件失败: {e}")
        return None


if __name__ == "__main__":
    # 连接数据库
    try:
        db = dmPython.connect(
            user='DAM_CLOUD',
            password='DAM_CLOUD',
            server='192.168.0.22',
            port=5555
        )

        # 执行查询
        results = query_dict_data(db)

        # 输出结果到控制台
        print_results(results)

        # 生成 Markdown 表格
        markdown_table = format_to_markdown(results)
        print("\n" + "=" * 50)
        print("Markdown 表格预览：")
        print("=" * 50)
        print(markdown_table)

        # 保存到本地文件
        print("\n" + "=" * 50)
        print("正在保存到本地文件...")
        print("=" * 50)
        local_file = save_to_local_file(markdown_table)

        # 上传到 Showdoc
        print("\n" + "=" * 50)
        print("正在上传到 Showdoc...")
        print("=" * 50)
        save_to_showdoc('大模型/资料', '系统字典数据', markdown_table)

        db.close()

    except Exception as e:
        print(f"数据库操作失败: {e}")
