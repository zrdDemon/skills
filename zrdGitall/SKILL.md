---
name: zrdGitall
description: Batch update multiple Git repositories and write commit statistics to database. Supports auto-branch detection, custom date range queries, and parallel repository processing.
---

# zrdGitall

批量更新多个 Git 仓库并统计代码改动信息，自动写入数据库。

## 功能特性

- 批量处理多个 Git 仓库
- 自动检测当前分支（无需手动指定）
- 先执行 `git pull` 更新代码
- **支持两种统计模式**：
  - 默认模式：统计最近 N 天的代码改动（默认7天）
  - 自定义模式：指定开始日期统计到今天（如从 2026-02-02 到今天）
- 将统计数据写入数据库表 `asset_codes_info`

## Git 仓库配置

支持以下仓库：

| 仓库路径 | 项目名称 |
|---------|---------|
| F:\claude\dam-cloud | dam-cloud |
| F:\claude\dam_cloud_web1 | dam_cloud_web1 |
| F:\claude\hy_cultural_assets | hy_cultural_assets |

## 数据库配置

- **主机**: 192.168.0.29
- **端口**: 29010
- **数据库**: dam
- **用户名**: root
- **密码**: 123456

## 数据库表结构

表名：`asset_codes_info`

| 字段名 | 类型 | 说明 |
|-------|------|------|
| date | DATE | 日期 |
| effective_lines | INT | 有效代码行数（新增-删除） |
| lines_deleted | INT | 删除的代码行数 |
| lines_added | INT | 新增的代码行数 |
| files | INT | 变动的文件数 |
| user_name | VARCHAR(100) | 用户名/作者 |
| project_name | VARCHAR(100) | 项目名称 |
| up_times | INT | 更新/提交次数 |

## 统计规则

1. **时间范围**: 支持两种模式
   - **默认模式**: 统计最近 N 天内的提交（默认7天）
   - **自定义模式**: 指定开始日期统计到今天（如从 2026-02-02 到今天）
2. **分支**: 自动检测当前分支
3. **更新**: 先执行 `git pull` 更新代码再统计

## 使用方式

### 调用 skill

当用户需要统计 Git 仓库代码改动时调用此 skill。

### 使用示例

```python
# 方式1：默认模式（统计最近7天）
main()

# 方式2：自定义天数（统计最近15天）
main(days=15)

# 方式3：指定开始日期（从2026-02-02到今天）
main(start_date='2026-02-02')

# 方式4：指定开始日期和分析天数
main(start_date='2026-02-02', analyze_days=30)
```

### 输出内容

处理完成后输出：
- 每个仓库的更新状态
- 统计结果摘要
- 数据库写入状态
- HTML 格式的统计报告

## 代码参考

参考文件：`references/git_count_mysql.py`

## 依赖

- Python 3.x
- `gitpython` - Git 操作
- `mysql-connector-python` - MySQL 数据库连接