---
name: zrdJenk
description: Jenkins build trigger tool. Dynamically triggers Jenkins jobs with configurable project name and branch parameters.
---

# ZRD Jenkins 构建工具

## Quick Start

通过技能调用触发 Jenkins 构建：

```
@zrdJenk hj_admin dev
```

或者：

```
@zrdJenk hj_site1 feature-branch
```

## 功能说明

本技能支持通过参数动态传入项目名称和分支，自动从配置文件读取 Jenkins 配置并触发构建。

## 配置信息

### Jenkins 服务器

- **地址**: http://192.168.0.26:10240/
- **用户名**: zrd
- **API Token**: 113b628e5506184da9a8f58f7b27c11e88

### 可用项目配置 (来自 jenkins_config.py)

| 项目名称 | 任务路径 | 默认分支 |
|---------|---------|---------|
| ai-server25 | job/ai-server25 | dev |
| hj_site1 | job/hj_site1 | dev |
| hj_com | job/hj_com | dev |

## 使用场景

### 1. 基本构建

触发指定项目的 dev 分支构建：

```
@zrdJenk hj_admin dev
```

### 2. 指定分支构建

触发指定项目的指定分支构建：

```
@zrdJenk hj_site1 feature-branch
```

### 3. 等待构建完成

构建并等待完成：

```
@zrdJenk hj_admin dev 并等待完成
```

## 构建参数

### 常用参数

| 参数名 | 说明 | 可选值 |
|-------|------|--------|
| BRANCH | Git 分支 | dev, master, test, release, feature/* |

## 输出信息

构建触发成功后返回以下信息：

- **构建状态**: success/fail
- **构建号**: 如 #123
- **队列 URL**: 构建队列地址
- **构建 URL**: 构建详情页地址

## 工作流程

1. 读取项目配置（从 jenkins_config.py）
2. 发送构建请求（带分支和参数）
3. 获取构建号
4. （可选）等待构建完成
5. 返回构建结果

## 错误处理

### 常见错误及解决方案

| 错误 | 原因 | 解决方案 |
|-----|------|---------|
| 401 Unauthorized | Token 错误或过期 | 重新生成 API Token |
| 404 Not Found | 任务路径错误 | 检查 job_path 配置 |
| 构建失败 | 代码或配置问题 | 查看 Jenkins 控制台输出 |

## 依赖文件

- `F:\claude\zrdTool\jenkins_build.py` - Jenkins 构建核心类
- `F:\claude\zrdTool\jenkins_config.py` - 配置文件
- `F:\claude\zrdTool\jenkins_cli.py` - 命令行工具

## 命令行使用

也可以直接使用命令行工具：

```bash
# 基本构建
python F:\claude\zrdTool\jenkins_cli.py hj-admin dev

# 等待完成
python F:\claude\zrdTool\jenkins_cli.py hj-admin dev --wait

# 带超时的等待
python F:\claude\zrdTool\jenkins_cli.py hj-admin dev --wait --timeout 600
```

## 注意事项

1. **API Token 安全**：不要将 Token 提交到代码仓库
2. **网络连通性**：确保能访问 Jenkins 服务器
3. **分支存在性**：确保指定的分支已存在
4. **构建队列**：Jenkins 可能会排队，请耐心等待
