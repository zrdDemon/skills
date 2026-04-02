# HJ_SITE 表结构文档

生成时间: 2026-03-16 10:14:13

表名前缀: `SITE_`

---

## SITE_CAREERS_POSITION

**备注**: 岗位招聘信息表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  |  |
| TITLE | VARCHAR | 200 | N |  |  |
| DEPARTMENT | VARCHAR | 200 | Y |  |  |
| LOCATION | VARCHAR | 32 | Y |  |  |
| SALARY | VARCHAR | 200 | Y |  |  |
| EDUCATION | VARCHAR | 32 | Y |  |  |
| EXPERIENCE | VARCHAR | 32 | Y |  |  |
| INTERNSHIP | TEXT | 2147483647 | Y |  |  |
| TEAM | TEXT | 2147483647 | Y |  |  |
| STATUS | VARCHAR | 32 | Y |  |  |
| SORT | INT | 4 | Y |  |  |
| COVERIMAGE_URLS | VARCHAR | 200 | Y |  |  |
| CREATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() |  |
| UPDATE_TIME | TIMESTAMP | 8 | Y | CURRENT_TIMESTAMP() |  |
| CREATOR | VARCHAR | 64 | Y |  |  |
| UPDATER | VARCHAR | 64 | Y |  |  |
| DELETED | BIT | 1 | N | BIN_TO_NUM(0) |  |
| TAGS_ARR | TEXT | 2147483647 | Y |  |  |

---

## SITE_CONSULT

**备注**: 咨询留言表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  |  |
| NAME | VARCHAR | 100 | N |  |  |
| PHONE | VARCHAR | 20 | N |  |  |
| EMAIL | VARCHAR | 100 | Y |  |  |
| COMPANY | VARCHAR | 200 | Y |  |  |
| POSITION | VARCHAR | 100 | Y |  |  |
| CONSULT_TYPE | VARCHAR | 50 | Y |  |  |
| MESSAGE | CLOB | 2147483647 | Y |  |  |
| CONTACT_TIME | VARCHAR | 50 | Y |  |  |
| IP_ADDRESS | VARCHAR | 50 | Y |  |  |
| SOURCE | VARCHAR | 100 | Y |  |  |
| IS_PROCESSED | VARCHAR | 100 | Y | '0' |  |
| PROCESS_RESULT | VARCHAR | 500 | Y |  |  |
| PROCESS_TIME | DATETIME | 8 | Y |  |  |
| PROCESS_BY | VARCHAR | 50 | Y |  |  |
| CREATOR | VARCHAR | 50 | Y |  |  |
| CREATE_TIME | DATETIME | 8 | Y |  |  |
| UPDATER | VARCHAR | 50 | Y |  |  |
| UPDATE_TIME | DATETIME | 8 | Y |  |  |
| REMARK | VARCHAR | 500 | Y |  |  |
| DELETED | CHAR | 1 | N | '0' |  |

---

## SITE_NEWS

**备注**: 动态资讯表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  |  |
| TITLE | VARCHAR | 200 | N |  |  |
| CATEGORY | VARCHAR | 50 | N |  |  |
| CONTENT | CLOB | 2147483647 | Y |  |  |
| COVER_IMAGE | VARCHAR | 500 | Y |  |  |
| PUBLISH_DATE | DATETIME | 8 | Y |  |  |
| SOURCE | VARCHAR | 100 | Y |  |  |
| AUTHOR | VARCHAR | 50 | Y |  |  |
| VIEW_COUNT | BIGINT | 8 | Y | 0 |  |
| IS_TOP | VARCHAR | 100 | Y | '0' |  |
| IS_HOT | VARCHAR | 100 | Y | '0' |  |
| STATUS | VARCHAR | 100 | Y | '1' |  |
| SORT_ORDER | INT | 4 | Y | 0 |  |
| CREATOR | VARCHAR | 50 | Y |  |  |
| CREATE_TIME | DATETIME | 8 | Y |  |  |
| UPDATER | VARCHAR | 50 | Y |  |  |
| UPDATE_TIME | DATETIME | 8 | Y |  |  |
| REMARK | VARCHAR | 500 | Y |  |  |
| DELETED | CHAR | 1 | Y | '0' |  |

---

## SITE_PARTY_BUILD

**备注**: 党建引领表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  |  |
| TITLE | VARCHAR | 200 | N |  |  |
| CATEGORY | VARCHAR | 50 | Y |  |  |
| COVER_IMAGE | VARCHAR | 500 | Y |  |  |
| ACTIVITY_DATE | DATETIME | 8 | Y |  |  |
| LOCATION | VARCHAR | 200 | Y |  |  |
| CONTENT | CLOB | 2147483647 | Y |  |  |
| PARTICIPANTS | VARCHAR | 500 | Y |  |  |
| ORGANIZER | VARCHAR | 100 | Y |  |  |
| GALLERY_IMAGES | CLOB | 2147483647 | Y |  |  |
| VIDEO_URL | VARCHAR | 500 | Y |  |  |
| VIEW_COUNT | BIGINT | 8 | Y | 0 |  |
| SORT_ORDER | INT | 4 | Y | 0 |  |
| STATUS | CHAR | 1 | Y | '1' |  |
| CREATOR | VARCHAR | 50 | Y |  |  |
| CREATE_TIME | DATETIME | 8 | Y |  |  |
| UPDATER | VARCHAR | 50 | Y |  |  |
| UPDATE_TIME | DATETIME | 8 | Y |  |  |
| REMARK | VARCHAR | 500 | Y |  |  |
| DELETED | CHAR | 1 | Y | '0' |  |

---

## SITE_SOLUTION

**备注**: 解决方案表

| 字段名 | 数据类型 | 长度 | 可空 | 默认值 | 备注 |
|--------|----------|------|------|--------|------|
| ID | BIGINT | 8 | N |  |  |
| TITLE | VARCHAR | 200 | N |  |  |
| SUBTITLE | VARCHAR | 200 | Y |  |  |
| CATEGORY | VARCHAR | 50 | Y |  |  |
| COVER_IMAGE | VARCHAR | 500 | Y |  |  |
| ICON | VARCHAR | 500 | Y |  |  |
| SUMMARY | VARCHAR | 500 | Y |  |  |
| CONTENT | CLOB | 2147483647 | Y |  |  |
| FEATURES | CLOB | 2147483647 | Y |  |  |
| ADVANTAGES | CLOB | 2147483647 | Y |  |  |
| CASE_STUDY | CLOB | 2147483647 | Y |  |  |
| SORT_ORDER | INT | 4 | Y | 0 |  |
| IS_RECOMMEND | VARCHAR | 100 | Y | '0' |  |
| VIEW_COUNT | BIGINT | 8 | Y | 0 |  |
| STATUS | VARCHAR | 100 | Y | '1' |  |
| CREATOR | VARCHAR | 50 | Y |  |  |
| CREATE_TIME | DATETIME | 8 | Y |  |  |
| UPDATER | VARCHAR | 50 | Y |  |  |
| UPDATE_TIME | DATETIME | 8 | Y |  |  |
| REMARK | VARCHAR | 500 | Y |  |  |
| DELETED | CHAR | 1 | Y | '0' |  |

---

