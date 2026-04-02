# locSw Skill

获取 Swagger API 文档信息的工具。

## 使用场景

当你需要：
- 查找特定接口的详细信息
- 列出某个模块的所有接口
- 获取接口的请求参数、响应参数等详细信息

## 使用方法

### 搜索特定接口

```
@locSw <模块类型> <搜索关键词> [请求方式]
```

示例：
- `@locSw digital asset-audit` - 搜索 digital 模块中包含 "asset-audit" 的接口
- `@locSw wood user get` - 搜索 wood 模块中包含 "user" 的 GET 接口
- `@locSw digital objection put` - 搜索 digital 模块中包含 "objection" 的 PUT 接口

**支持的请求方式**：
- `get` - GET 请求
- `post` - POST 请求
- `put` - PUT 请求
- `delete` - DELETE 请求
- `patch` - PATCH 请求

### 列出所有接口

```
@locSw <模块类型> --list [路径前缀]
```

示例：
- `@locSw digital --list` - 列出 digital 模块的所有接口
- `@locSw digital --list /damp-app-api` - 列出 digital 模块中以 /damp-app-api 开头的接口

## 支持的模块类型

- `digital` - 数字资产模块
- `wood` - 木业模块
- `cultural` - 文化模块
- 等等...（根据实际的模块类型）

## 输出格式

### 搜索接口输出

```markdown
**接口地址**: `/admin-api/digital/asset-audit/page`
**请求方式**: `POST`
**接口名称**: `获取资产审核分页`

**请求参数**:
| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema |
| -------- | -------- | -------- | -------- | -------- | ------ |
...
```

### 列出所有接口输出

```markdown
## 所有API接口列表
| 接口URL | 请求方式 | 接口描述 |
| ------- | -------- | -------- |
| `/admin-api/digital/asset/page` | `POST` | 获取资产分页 |
...
```

## 注意事项

1. 确保 API 服务可访问（默认使用 `https://www.whhnhy.com:38866` 或 `http://127.0.0.1:48080`）
2. 搜索支持模糊匹配，会匹配路径、接口名称、操作ID
3. 接口文档格式基于 OpenAPI 3.0 规范
