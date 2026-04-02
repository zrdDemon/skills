---
name: zrdDaterb
description: Use when generating daily work summary reports (日报) from git commits across multiple repositories. Automatically updates repositories, fetches commit messages, groups by author, and formats to table with max 8 items per person.
---

# zrdDaterb - Daily Work Summary from Git

## Overview

Automated daily report generation tool that aggregates git commit messages across multiple repositories and formats them into structured work summaries grouped by author.

## When to Use

- User asks for "日报" (daily report), "工作总结" (work summary), or "commit汇总"
- Need to generate daily/weekly work summaries from git history
- Require formatted table output grouped by team members

## Workflow

```dot
digraph zrdDaterb_flow {
    "Start" [shape=diamond];
    "Update All Repos" [shape=box];
    "Get Today's Commits" [shape=box];
    "Group by Author" [shape=box];
    "Format to Table (max 8/person)" [shape=box];
    "Output Summary" [shape=doublecircle];

    "Start" -> "Update All Repos";
    "Update All Repos" -> "Get Today's Commits";
    "Get Today's Commits" -> "Group by Author";
    "Group by Author" -> "Format to Table (max 8/person)";
    "Format to Table (max 8/person)" -> "Output Summary";
}
```

## Configuration

**Default Repositories:**
- `F:\claude\dam-cloud`
- `F:\claude\dam_cloud_web1`
- `F:\claude\hy_cultural_assets`
- `F:\claude\hj_site1`

## Output Format

Each item follows the pattern:
```
序号.完成XX(X月XX日完成)
```

Date is set to tomorrow's month/day.

**Example:**
```
张三:
1.完成文化资产bug的整理(2月27日完成)
2.完成文化资产一期bug的前后端ai修复(2月27日完成)
3.完成数字员工的调研(2月27日完成)
4.完成指导开发使用ai进行氛围编程(2月27日完成)
5.完成需求的ai拆分(2月27日完成)
6.完成通过氛围编程设计页面原型的优化(2月27日完成)
7.完成开发任务plan模式的拆解(2月27日完成)
```

## Implementation

Use the provided `daterb.js` script for automated execution:

```bash
node C:\Users\Administrator\.claude\skills\zrdDaterb\daterb.js
```

**Output:**
- Console display of the daily report
- TXT file saved to `C:\Users\Administrator\.claude\skills\zrdDaterb\reports\日报_YYYYMMDD_HHMMSS.txt`
- Each author's tasks listed with line breaks

**Prerequisites:**
- Node.js installed
- Git and Python with GitPython library installed

## Implementation Steps

### Step 1: Update Git Repositories

```bash
cd F:\claude\dam-cloud && git pull
cd F:\claude\dam_cloud_web1 && git pull
cd F:\claude\hy_cultural_assets && git pull
cd F:\claude\hj_site1 && git pull
```

### Step 2: Get Today's Git Commit Messages

Use `git log` with today's date:
```bash
git log --since="today" --pretty=format:"%an|%s" --all
```

### Step 3: Group and Format by Author

1. Parse commit messages by author
2. Extract key work items from commit messages
3. Format each item as "完成XX(X月XX日完成)"
4. Limit to 8 items per author
5. Use tomorrow's date for completion date

### Step 4: Output Table Format

Display results grouped by author with numbered items.

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Forgetting to pull latest changes | Always run `git pull` first |
| Wrong date format | Use "X月X日完成" format |
| Exceeding 8 items per person | Truncate and summarize overflow |
| Not grouping by author | Group commits before formatting |

## Customization

To add more repositories, modify the `repos` array in `daterb.js`:

```javascript
const repos = [
    'F:\\claude\\dam-cloud',
    'F:\\claude\\dam_cloud_web1',
    'F:\\claude\\hy_cultural_assets',
    'F:\\claude\\hj_site1'
];
```
