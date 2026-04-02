




# DAM_CLOUD 表结构文档

生成时间: 2026-03-06 09:20:24

表名前缀: `INFRA_`

---

## INFRA_AI_PROMPT_WORD

**备注**: ai提示词管理

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 参数主键 |
| TITLE | VARCHAR | 256 | N |  | 标题 |
| CONTENT | TEXT | 2147483647 | Y |  | 内容 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_API_ACCESS_LOG

**备注**: API 访问日志表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 日志主键 |
| TRACE_ID | VARCHAR | 64 | N | '' | 链路追踪编号 |
| USER_ID | BIGINT | 8 | N | 0 | 用户编号 |
| USER_TYPE | TINYINT | 1 | N | 0 | 用户类型 |
| APPLICATION_NAME | VARCHAR | 50 | N |  | 应用名 |
| REQUEST_METHOD | VARCHAR | 16 | N | '' | 请求方法名 |
| REQUEST_URL | VARCHAR | 255 | N | '' | 请求地址 |
| REQUEST_PARAMS | VARCHAR | 8000 | N | '' | 请求参数 |
| USER_IP | VARCHAR | 50 | N |  | 用户 IP |
| USER_AGENT | VARCHAR | 512 | N |  | 浏览器 UA |
| BEGIN_TIME | TIMESTAMP | 8 | N |  | 开始请求时间 |
| END_TIME | TIMESTAMP | 8 | N |  | 结束请求时间 |
| DURATION | INT | 4 | N |  | 执行时长 |
| RESULT_CODE | INT | 4 | N | 0 | 结果码 |
| RESULT_MSG | VARCHAR | 512 | Y | '' | 结果提示 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TENANT_ID | BIGINT | 8 | N | 0 | 租户编号 |

---

## INFRA_API_ERROR_LOG

**备注**: 系统异常日志

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| TRACE_ID | VARCHAR | 64 | N |  | 链路追踪编号 |
| USER_ID | BIGINT | 8 | N | 0 | 用户编号 |
| USER_TYPE | TINYINT | 1 | N | 0 | 用户类型 |
| APPLICATION_NAME | VARCHAR | 50 | N |  | 应用名 |
| REQUEST_METHOD | VARCHAR | 16 | N |  | 请求方法名 |
| REQUEST_URL | VARCHAR | 255 | N |  | 请求地址 |
| REQUEST_PARAMS | TEXT | 2147483647 | N |  | 请求参数 |
| USER_IP | VARCHAR | 50 | N |  | 用户 IP |
| USER_AGENT | VARCHAR | 512 | N |  | 浏览器 UA |
| EXCEPTION_TIME | TIMESTAMP | 8 | N |  | 异常发生时间 |
| EXCEPTION_NAME | VARCHAR | 128 | N | '' | 异常名 |
| EXCEPTION_MESSAGE | TEXT | 2147483647 | N |  | 异常导致的消息 |
| EXCEPTION_ROOT_CAUSE_MESSAGE | TEXT | 2147483647 | N |  | 异常导致的根消息 |
| EXCEPTION_STACK_TRACE | TEXT | 2147483647 | N |  | 异常的栈轨迹 |
| EXCEPTION_CLASS_NAME | VARCHAR | 512 | N |  | 异常发生的类全名 |
| EXCEPTION_FILE_NAME | VARCHAR | 512 | N |  | 异常发生的类文件 |
| EXCEPTION_METHOD_NAME | VARCHAR | 512 | N |  | 异常发生的方法名 |
| EXCEPTION_LINE_NUMBER | INT | 4 | N |  | 异常发生的方法所在行 |
| PROCESS_STATUS | TINYINT | 1 | N |  | 处理状态 |
| PROCESS_TIME | TIMESTAMP | 8 | Y |  | 处理时间 |
| PROCESS_USER_ID | INT | 4 | Y | 0 | 处理用户编号 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TENANT_ID | BIGINT | 8 | N | 0 | 租户编号 |

---

## INFRA_CODEGEN_COLUMN

**备注**: 代码生成表字段定义

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| TABLE_ID | BIGINT | 8 | N |  | 表编号 |
| COLUMN_NAME | VARCHAR | 200 | N |  | 字段名 |
| DATA_TYPE | VARCHAR | 100 | N |  | 字段类型 |
| COLUMN_COMMENT | VARCHAR | 500 | N |  | 字段描述 |
| NULLABLE | BIT | 1 | N |  | 是否允许为空 |
| PRIMARY_KEY | BIT | 1 | N |  | 是否主键 |
| IS_INCREMENT | CHAR | 10 | N |  | 是否自增 |
| ORDINAL_POSITION | INT | 4 | N |  | 排序 |
| JAVA_TYPE | VARCHAR | 32 | N |  | Java 属性类型 |
| JAVA_FIELD | VARCHAR | 64 | N |  | Java 属性名 |
| DICT_TYPE | VARCHAR | 200 | Y | '' | 字典类型 |
| EXAMPLE | VARCHAR | 64 | Y |  | 数据示例 |
| CREATE_OPERATION | BIT | 1 | N |  | 是否为 Create 创建操作的字段 |
| UPDATE_OPERATION | BIT | 1 | N |  | 是否为 Update 更新操作的字段 |
| LIST_OPERATION | BIT | 1 | N |  | 是否为 List 查询操作的字段 |
| LIST_OPERATION_CONDITION | VARCHAR | 32 | N | '=' | List 查询操作的条件类型 |
| LIST_OPERATION_RESULT | BIT | 1 | N |  | 是否为 List 查询操作的返回字段 |
| HTML_TYPE | VARCHAR | 32 | N |  | 显示类型 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_CODEGEN_TABLE

**备注**: 代码生成表定义

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| DATA_SOURCE_CONFIG_ID | BIGINT | 8 | N |  | 数据源配置的编号 |
| SCENE | TINYINT | 1 | N | 1 | 生成场景 |
| TABLE_NAME | VARCHAR | 200 | N | '' | 表名称 |
| TABLE_COMMENT | VARCHAR | 500 | N | '' | 表描述 |
| REMARK | VARCHAR | 500 | Y |  | 备注 |
| MODULE_NAME | VARCHAR | 300 | N |  | 模块名 |
| BUSINESS_NAME | VARCHAR | 300 | N |  | 业务名 |
| CLASS_NAME | VARCHAR | 100 | N | '' | 类名称 |
| CLASS_COMMENT | VARCHAR | 200 | N |  | 类描述 |
| AUTHOR | VARCHAR | 50 | N |  | 作者 |
| TEMPLATE_TYPE | TINYINT | 1 | N | 1 | 模板类型 |
| FRONT_TYPE | TINYINT | 1 | N |  | 前端类型 |
| PARENT_MENU_ID | BIGINT | 8 | Y |  | 父菜单编号 |
| MASTER_TABLE_ID | BIGINT | 8 | Y |  | 主表的编号 |
| SUB_JOIN_COLUMN_ID | BIGINT | 8 | Y |  | 子表关联主表的字段编号 |
| SUB_JOIN_MANY | BIT | 1 | Y |  | 主表与子表是否一对多 |
| TREE_PARENT_COLUMN_ID | BIGINT | 8 | Y |  | 树表的父字段编号 |
| TREE_NAME_COLUMN_ID | BIGINT | 8 | Y |  | 树表的名字字段编号 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_CODEGEN_TEMPLATE

**备注**: 代码生成模板

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 主键 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建人 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新人 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 删除标志 |
| SCHEME_CODE | VARCHAR | 100 | Y |  | 方案编码 |
| TEMPLE_NAME | VARCHAR | 1000 | Y |  | 模板名称 |
| FILE_NAME | VARCHAR | 1000 | Y |  | 文件名称 |
| TARGET_PACKAGE | VARCHAR | 1000 | Y |  | 目标包路径 |
| TEMPLATE_CONTENT | TEXT | 2147483647 | Y |  | 模板内容 |
| TEMPLATE_TYPE | VARCHAR | 100 | Y |  | 模板文件类型 |

---

## INFRA_CONFIG

**备注**: 参数配置表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | INT | 4 | N |  | 参数主键 |
| CATEGORY | VARCHAR | 50 | N |  | 参数分组 |
| TYPE | TINYINT | 1 | N |  | 参数类型 |
| NAME | VARCHAR | 100 | N | '' | 参数名称 |
| CONFIG_KEY | VARCHAR | 100 | N | '' | 参数键名 |
| VALUE | VARCHAR | 500 | N | '' | 参数键值 |
| VISIBLE | BIT | 1 | N |  | 是否可见 |
| REMARK | VARCHAR | 500 | Y |  | 备注 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_DATA_SOURCE_CONFIG

**备注**: 数据源配置表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 主键编号 |
| NAME | VARCHAR | 100 | N | '' | 参数名称 |
| URL | VARCHAR | 1024 | N |  | 数据源连接 |
| USERNAME | VARCHAR | 255 | N |  | 用户名 |
| PASSWORD | VARCHAR | 255 | N | '' | 密码 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_DEMO01_CONTACT

**备注**: 示例联系人表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| NAME | VARCHAR | 100 | N | '' | 名字 |
| SEX | TINYINT | 1 | N |  | 性别 |
| BIRTHDAY | TIMESTAMP | 8 | N |  | 出生年 |
| DESCRIPTION | VARCHAR | 255 | N |  | 简介 |
| AVATAR | VARCHAR | 512 | Y |  | 头像 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TENANT_ID | BIGINT | 8 | N | 0 | 租户编号 |

---

## INFRA_DEMO02_CATEGORY

**备注**: 示例分类表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| NAME | VARCHAR | 100 | N | '' | 名字 |
| PARENT_ID | BIGINT | 8 | N |  | 父级编号 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TENANT_ID | BIGINT | 8 | N | 0 | 租户编号 |

---

## INFRA_DEMO03_COURSE

**备注**: 学生课程表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| STUDENT_ID | BIGINT | 8 | N |  | 学生编号 |
| NAME | VARCHAR | 100 | N | '' | 名字 |
| SCORE | TINYINT | 1 | N |  | 分数 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TENANT_ID | BIGINT | 8 | N | 0 | 租户编号 |

---

## INFRA_DEMO03_GRADE

**备注**: 学生班级表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| STUDENT_ID | BIGINT | 8 | N |  | 学生编号 |
| NAME | VARCHAR | 100 | N | '' | 名字 |
| TEACHER | VARCHAR | 255 | N |  | 班主任 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TENANT_ID | BIGINT | 8 | N | 0 | 租户编号 |

---

## INFRA_DEMO03_STUDENT

**备注**: 学生表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| NAME | VARCHAR | 100 | N | '' | 名字 |
| SEX | TINYINT | 1 | N |  | 性别 |
| BIRTHDAY | TIMESTAMP | 8 | N |  | 出生日期 |
| DESCRIPTION | VARCHAR | 255 | N |  | 简介 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TENANT_ID | BIGINT | 8 | N | 0 | 租户编号 |

---

## INFRA_FILE

**备注**: 文件表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 文件编号 |
| CONFIG_ID | BIGINT | 8 | Y |  | 配置编号 |
| NAME | VARCHAR | 512 | Y |  | 文件名 |
| PATH | VARCHAR | 512 | N |  | 文件路径 |
| URL | VARCHAR | 1024 | N |  | 文件 URL |
| TYPE | VARCHAR | 128 | Y |  | 文件类型 |
| SIZE | INT | 4 | N |  | 文件大小 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_FILE_CONFIG

**备注**: 文件配置表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| NAME | VARCHAR | 63 | N |  | 配置名 |
| STORAGE | TINYINT | 1 | N |  | 存储器 |
| REMARK | VARCHAR | 255 | Y |  | 备注 |
| MASTER | BIT | 1 | N |  | 是否为主配置 |
| CONFIG | VARCHAR | 4096 | N |  | 存储配置 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_FILE_CONTENT

**备注**: 文件表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 编号 |
| CONFIG_ID | BIGINT | 8 | N |  | 配置编号 |
| PATH | VARCHAR | 512 | N |  | 文件路径 |
| CONTENT | BLOB | 2147483647 | N |  | 文件内容 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_JOB

**备注**: 定时任务表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 任务编号 |
| NAME | VARCHAR | 32 | N |  | 任务名称 |
| STATUS | TINYINT | 1 | N |  | 任务状态 |
| HANDLER_NAME | VARCHAR | 64 | N |  | 处理器的名字 |
| HANDLER_PARAM | VARCHAR | 255 | Y |  | 处理器的参数 |
| CRON_EXPRESSION | VARCHAR | 32 | N |  | CRON 表达式 |
| RETRY_COUNT | INT | 4 | N | 0 | 重试次数 |
| RETRY_INTERVAL | INT | 4 | N | 0 | 重试间隔 |
| MONITOR_TIMEOUT | INT | 4 | N | 0 | 监控超时时间 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_JOB_LOG

**备注**: 定时任务日志表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 日志编号 |
| JOB_ID | BIGINT | 8 | N |  | 任务编号 |
| HANDLER_NAME | VARCHAR | 64 | N |  | 处理器的名字 |
| HANDLER_PARAM | VARCHAR | 255 | Y |  | 处理器的参数 |
| EXECUTE_INDEX | TINYINT | 1 | N | 1 | 第几次执行 |
| BEGIN_TIME | TIMESTAMP | 8 | N |  | 开始执行时间 |
| END_TIME | TIMESTAMP | 8 | Y |  | 结束执行时间 |
| DURATION | INT | 4 | Y |  | 执行时长 |
| STATUS | TINYINT | 1 | N |  | 任务状态 |
| RESULT | VARCHAR | 4000 | Y | '' | 结果数据 |
| CREATOR | VARCHAR | 64 | Y | '' | 创建者 |
| CREATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATER | VARCHAR | 64 | Y | '' | 更新者 |
| UPDATE_TIME | TIMESTAMP | 8 | N | CURRENT_TIMESTAMP() | 更新时间 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_QRCODE_CONFIG

**备注**: 二维码配置表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 主键ID |
| QRCODE_TYPE | VARCHAR | 32 | Y |  | 二维码类型 #qrcode_type |
| QRCODE_JSON | CLOB | 2147483647 | Y |  | 二维码配置JSON |
| CREATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 更新时间 |
| CREATOR | VARCHAR | 64 | Y |  | 创建人 |
| UPDATER | VARCHAR | 64 | Y |  | 更新人 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_QR_CODE_FORM

**备注**: 二维码表单数据表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 主键ID |
| QR_CODE_RECORD_ID | BIGINT | 8 | N |  | 二维码记录ID * |
| QR_CODE_FORM_JSON | CLOB | 2147483647 | N |  | 二维码表单JSON数据 * |
| CREATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 更新时间 |
| CREATOR | VARCHAR | 64 | Y |  | 创建人 |
| UPDATER | VARCHAR | 64 | Y |  | 更新人 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |

---

## INFRA_QR_CODE_RECORD

**备注**: 二维码生成记录表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 记录ID |
| QR_CODE_TYPE | VARCHAR | 32 | N |  | 二维码类型 #qrcode_type |
| CREATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 更新时间 |
| CREATOR | VARCHAR | 64 | Y |  | 创建人 |
| UPDATER | VARCHAR | 64 | Y |  | 更新人 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| QR_CODE_DETAIL | TEXT | 2147483647 | N |  | 内容 |
| QR_CODE | TEXT | 2147483647 | Y |  | 二维码 |
| STYLE | TEXT | 2147483647 | Y |  | 样式 |

---

## INFRA_TAG

**备注**: 标签管理表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 主键ID |
| TAG_NAME | VARCHAR | 32 | Y |  | 标签名称 |
| USAGE_COUNT | BIGINT | 8 | Y |  | 使用量 |
| STATUS | VARCHAR | 32 | Y |  | 当前状态#off_shelf_status |
| SORT | INT | 4 | Y |  | 排序 |
| CREATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 更新时间 |
| CREATOR | VARCHAR | 64 | Y |  | 创建人 |
| UPDATER | VARCHAR | 64 | Y |  | 更新人 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| TAG_DESC | TEXT | 2147483647 | Y |  | 标签内容 |
| TAG_IMAGE_URLS | TEXT | 2147483647 | Y |  | 标签图片 |
| TAG_DESCRIPTION | VARCHAR | 2000 | Y |  | 描述 |

---

## INFRA_TEMPLATE

**备注**: 模板管理表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  | 主键ID |
| TEMPLATE_CODE | VARCHAR | 32 | Y |  | 模板编号 |
| TEMPLATE_IMAGE_URLS | VARCHAR | 8188 | Y |  | 模板图片 |
| TEMPLATE_NAME | VARCHAR | 64 | Y |  | 模板名称 |
| USAGE_COUNT | BIGINT | 8 | Y | 0 | 使用量 |
| STATUS | VARCHAR | 32 | Y |  | 当前状态#off_shelf_status |
| SORT | INT | 4 | Y |  | 排序 |
| CREATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 创建时间 |
| UPDATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() | 更新时间 |
| CREATOR | VARCHAR | 64 | Y |  | 创建人 |
| UPDATER | VARCHAR | 64 | Y |  | 更新人 |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) | 是否删除 |
| BUSINESS_TYPE | INT | 4 | Y |  | 业务类别 |
| SCENE_TYPE | INT | 4 | Y |  | 场景类别 |
| TEMPLATE_DESC | TEXT | 2147483647 | Y |  | 模板内容 |
| INTRODUCTION | VARCHAR | 256 | Y |  | 模版简介 |
| TEMPLATE_IMAGE | TEXT | 2147483647 | Y |  | 模板的二维码图片 |
| URL | VARCHAR | 64 | Y |  | 接口url |
| HTML_CONT | TEXT | 2147483647 | Y |  | html模板 |
| INFO_DESC | CHAR | 2000 | Y |  | 二维码描述 |
| TEMPLATE_TYPE | VARCHAR | 100 | Y | 1 | 1业务模板 2系统自带 |
| TEMPLATE_DESCRIPTION | VARCHAR | 2000 | Y |  | 描述 |

---

