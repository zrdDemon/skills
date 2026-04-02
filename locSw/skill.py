"""
locSw - Swagger API 文档查询工具

获取 Swagger API 文档信息，支持搜索特定接口和列出所有接口。
"""

import requests
from typing import Optional, Tuple


def search_api_endpoint(module_type: str, search_term: str, base_url: str = "https://www.whhnhy.com:38866") -> dict:
    """
    搜索特定的 API 接口

    Args:
        module_type: 模块类型（如 digital, wood, cultural 等）
        search_term: 搜索关键词
        base_url: API 基础 URL

    Returns:
        包含结果的字典，格式：{'result': 'markdown 格式的接口信息'}
    """
    try:
        url = f"{base_url}/admin-api/{module_type}/v3/api-docs"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        spec = resp.json()
    except requests.exceptions.ProxyError:
        return {'result': f"代理连接错误：无法连接到 {url}，请检查网络或代理设置"}
    except requests.exceptions.ConnectionError:
        return {'result': f"连接错误：无法连接到 {url}，请检查网络连接"}
    except requests.exceptions.Timeout:
        return {'result': f"超时错误：请求 {url} 超时，请稍后重试"}
    except requests.exceptions.RequestException as e:
        return {'result': f"请求错误：访问 {url} 时发生错误: {str(e)}"}
    except ValueError:
        return {'result': f"解析错误：无法解析API响应，请确认API地址是否正确"}

    # 查找匹配的接口
    path, method, details = _find_endpoint_by_name(spec, search_term)

    if path:
        result = f"找到匹配的接口:\n\n"
        result += _generate_endpoint_info(path, method, details, spec)
        return {'result': result}
    else:
        return {'result': f"未找到包含 '{search_term}' 的接口"}


def list_all_endpoints(module_type: str, prefix: Optional[str] = None, base_url: str = "https://www.whhnhy.com:38866") -> dict:
    """
    列出指定模块的所有接口

    Args:
        module_type: 模块类型（如 digital, wood, cultural 等）
        prefix: 路径前缀过滤（可选）
        base_url: API 基础 URL

    Returns:
        包含结果的字典，格式：{'result': 'markdown 格式的接口列表'}
    """
    try:
        url = f"{base_url}/admin-api/{module_type}/v3/api-docs"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        spec = resp.json()
    except requests.exceptions.ProxyError:
        return {'result': f"代理连接错误：无法连接到 {url}，请检查网络或代理设置"}
    except requests.exceptions.ConnectionError:
        return {'result': f"连接错误：无法连接到 {url}，请检查网络连接"}
    except requests.exceptions.Timeout:
        return {'result': f"超时错误：请求 {url} 超时，请稍后重试"}
    except requests.exceptions.RequestException as e:
        return {'result': f"请求错误：访问 {url} 时发生错误: {str(e)}"}
    except ValueError:
        return {'result': f"解析错误：无法解析API响应，请确认API地址是否正确"}

    # 生成所有接口的 Markdown 表格
    result = _generate_all_endpoints_table(spec, prefix)
    return {'result': result}


def _find_endpoint_by_name(spec: dict, search_term: str) -> Tuple:
    """根据接口名称模糊匹配找到第一个匹配的接口"""
    search_lower = search_term.lower()

    for path, methods in spec['paths'].items():
        # 检查路径是否匹配
        if search_lower in path.lower():
            for method, details in methods.items():
                return path, method, details

        # 检查每个方法的详细信息
        for method, details in methods.items():
            if 'summary' in details and search_lower in details['summary'].lower():
                return path, method, details
            if 'operationId' in details and search_lower in details['operationId'].lower():
                return path, method, details

    return None, None, None


def _get_param_details(schema_ref: str, spec: dict) -> dict:
    """获取 schema 引用的参数详情"""
    if not schema_ref or not schema_ref.startswith("#/components/schemas/"):
        return {}

    schema_name = schema_ref.split("/")[-1]
    schemas = spec.get("components", {}).get("schemas", {})
    return schemas.get(schema_name, {})


def _format_parameters(params: list, spec: dict, indent_level: int = 0) -> str:
    """格式化参数表格"""
    if not params:
        return "\n"

    indent = "    " * indent_level
    result = "\n| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema |\n"
    result += "| -------- | -------- | -------- | -------- | -------- | ------ |\n"

    for param in params:
        name = param.get("name", "")
        desc = param.get("description", "")
        param_in = param.get("in", "")
        required = "是" if param.get("required", False) else "否"

        param_schema = param.get("schema", {})
        data_type = ""
        schema_ref = ""

        if "$ref" in param_schema:
            schema_ref = param_schema["$ref"]
            data_type = schema_ref.split('/')[-1]
            schema_details = _get_param_details(schema_ref, spec)
            if "properties" in schema_details:
                result += f"|{indent}{name}|{desc}|{param_in}|{required}|{data_type}|{data_type}|\n"
                for prop_name, prop_details in schema_details.get("properties", {}).items():
                    prop_desc = prop_details.get("description", "")
                    prop_type = prop_details.get("type", "")
                    result += f"|    {prop_name}|{prop_desc}|||{prop_type}||\n"
            else:
                result += f"|{indent}{name}|{desc}|{param_in}|{required}|{data_type}|{data_type}|\n"
        else:
            data_type = param_schema.get("type", "")
            result += f"|{indent}{name}|{desc}|{param_in}|{required}|{data_type}|{schema_ref.split('/')[-1] if schema_ref else ''}|\n"

    return result


def _format_schema_properties(schema_details: dict, spec: dict, indent_level: int = 0) -> str:
    """格式化 schema 属性表格"""
    if not schema_details:
        return "\n"

    properties = schema_details.get("properties", {})
    if not properties:
        return "\n"

    indent = "    " * indent_level
    result = "\n| 参数名称 | 参数说明 | 类型 | schema |\n"
    result += "| -------- | -------- | ---- | ------ |\n"

    for prop_name, prop_details in properties.items():
        desc = prop_details.get("description", "")
        prop_type = prop_details.get("type", "")
        schema_ref = prop_details.get("$ref", "")

        if prop_type == "array" and "items" in prop_details:
            items = prop_details["items"]
            if "$ref" in items:
                items_ref = items["$ref"].split('/')[-1]
                result += f"|{indent}{prop_name}|{desc}|array|{items_ref}|\n"
                item_schema_details = _get_param_details(items["$ref"], spec)
                if "properties" in item_schema_details:
                    result += _format_schema_properties(item_schema_details, spec, indent_level + 1)[1:]
            else:
                result += f"|{indent}{prop_name}|{desc}|{prop_type}|{items.get('type', '')}|\n"
        elif schema_ref:
            ref_type = schema_ref.split('/')[-1]
            result += f"|{indent}{prop_name}|{desc}|{prop_type}|{ref_type}|\n"
            ref_schema_details = _get_param_details(schema_ref, spec)
            if "properties" in ref_schema_details:
                result += _format_schema_properties(ref_schema_details, spec, indent_level + 1)[1:]
        else:
            result += f"|{indent}{prop_name}|{desc}|{prop_type}|{schema_ref.split('/')[-1] if schema_ref else ''}|\n"

    return result


def _format_request_body(content: dict, spec: dict) -> str:
    """格式化请求体参数表格"""
    json_schema = None
    if "application/json" in content:
        json_schema = content["application/json"].get("schema", {})
    elif "*/*" in content:
        json_schema = content["*/*"].get("schema", {})
    else:
        for content_type, content_details in content.items():
            json_schema = content_details.get("schema", {})
            break

    if not json_schema:
        return "\n"

    schema_ref = json_schema.get("$ref", "")
    if schema_ref:
        schema_details = _get_param_details(schema_ref, spec)
        return _format_schema_properties(schema_details, spec)

    return _format_schema_properties(json_schema, spec)


def _format_response(response: dict, spec: dict) -> str:
    """格式化响应参数表格"""
    content = response.get("content", {})

    json_schema = None
    if "application/json" in content:
        json_schema = content["application/json"].get("schema", {})
    elif "*/*" in content:
        json_schema = content["*/*"].get("schema", {})
    else:
        for content_type, content_details in content.items():
            json_schema = content_details.get("schema", {})
            break

    if not json_schema:
        return "\n"

    schema_ref = json_schema.get("$ref", "")
    if schema_ref:
        schema_details = _get_param_details(schema_ref, spec)
        return _format_schema_properties(schema_details, spec)

    return _format_schema_properties(json_schema, spec)


def _generate_endpoint_info(path: str, method: str, details: dict, spec: dict) -> str:
    """生成接口信息的 markdown 格式字符串"""
    result = f"**接口地址**: `{path}`\n\n"
    result += f"**请求方式**: `{method.upper()}`\n\n"

    interface_name = details.get("summary", "")
    if interface_name:
        result += f"**接口名称**: `{interface_name}`\n\n"

    # 请求参数
    result += "**请求参数**:\n\n"
    parameters = details.get("parameters", [])
    result += _format_parameters(parameters, spec)

    # 请求体
    request_body = details.get("requestBody", {})
    if request_body:
        content = request_body.get("content", {})
        if content:
            result += _format_request_body(content, spec)

    # 响应参数
    result += "**响应参数**:\n\n"
    responses = details.get("responses", {})
    success_response = responses.get("200") or responses.get("201") or responses.get("default")
    if success_response:
        result += _format_response(success_response, spec)
    else:
        result += "\n\n"

    return result


def _generate_all_endpoints_table(spec: dict, prefix: Optional[str] = None) -> str:
    """根据 API 规范生成所有接口的 Markdown 表格"""
    paths = spec.get('paths', {})

    if not paths:
        return "该API文档中没有找到任何接口定义"

    table = "## 所有API接口列表\n\n"
    table += "| 接口URL | 请求方式 | 接口描述 |\n"
    table += "| ------- | -------- | -------- |\n"

    for path, methods in paths.items():
        if prefix and not path.startswith(prefix):
            continue

        for method, details in methods.items():
            description = details.get('summary', '')
            if not description:
                description = details.get('operationId', f"接口 {method.upper()} {path}")
            table += f"| `{path}` | `{method.upper()}` | {description} |\n"

    return table


# CLI 入口点
if __name__ == '__main__':
    import sys
    import io

    # 设置 UTF-8 编码输出
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

    if len(sys.argv) < 2:
        print("用法:")
        print("  搜索接口: python skill.py <模块类型> <搜索关键词>")
        print("  列出接口: python skill.py <模块类型> --list [前缀]")
        sys.exit(1)

    module_type = sys.argv[1]

    if len(sys.argv) >= 3:
        if sys.argv[2] == "--list":
            prefix = sys.argv[3] if len(sys.argv) > 3 else None
            result = list_all_endpoints(module_type, prefix)
            print(result['result'])
        else:
            search_term = sys.argv[2]
            result = search_api_endpoint(module_type, search_term)
            print(result['result'])
    else:
        print("错误：请提供搜索关键词或使用 --list 列出所有接口")
        sys.exit(1)
