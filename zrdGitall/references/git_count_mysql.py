"""
Git 仓库代码统计工具
批量更新多个 Git 仓库并将改动信息写入数据库
执行完成后生成统计分析报表
"""
from collections import defaultdict
from datetime import datetime, timedelta
import os

import mysql.connector
from git import Repo


# Git 仓库配置
REPOSITORIES = [
    {
        'path': r'F:\claude\dam-cloud',
        'project_name': 'dam-cloud'
    },
    {
        'path': r'F:\claude\dam_cloud_web1',
        'project_name': 'dam_cloud_web1'
    },
    {
        'path': r'F:\claude\hy_cultural_assets',
        'project_name': 'hy_cultural_assets'
    }
]

# 数据库配置
DB_CONFIG = {
    'host': '192.168.0.29',
    'database': 'dam',
    'port': '29010',
    'user': 'root',
    'password': '123456',
    'charset': 'utf8mb4'
}

# 输出目录
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'reports')
os.makedirs(OUTPUT_DIR, exist_ok=True)


def execute_sql(cursor, sql, data=None):
    """
    执行 SQL 语句

    Args:
        cursor: 数据库游标
        sql: SQL 语句
        data: 参数数据（可选）

    Returns:
        bool: 是否执行成功
    """
    try:
        if data is None:
            cursor.execute(sql)
        else:
            cursor.execute(sql, data)
        return True
    except mysql.connector.Error as e:
        print(f"数据库操作出现错误: {e}")
        return False


def process_repository(repo_path, project_name, cursor, connection, start_date=None, days=7):
    """
    处理单个 Git 仓库

    Args:
        repo_path: Git 仓库路径
        project_name: 项目名称
        cursor: 数据库游标
        connection: 数据库连接
        start_date: 统计开始日期，格式为 'YYYY-MM-DD'，如果为 None 则使用 days 参数
        days: 统计最近 N 天的提交（仅在 start_date 为 None 时生效）
    """
    print(f"\n{'='*50}")
    print(f"处理仓库: {project_name}")
    print(f"路径: {repo_path}")
    print(f"{'='*50}")

    try:
        # 初始化仓库
        repo = Repo(repo_path)

        # 获取当前分支
        current_branch = repo.active_branch.name
        print(f"当前分支: {current_branch}")

        # 执行 git pull 更新代码
        print("正在执行 git pull...")
        origin = repo.remote()
        pull_info = origin.pull()

        if pull_info:
            print(f"更新完成，更新了 {len(pull_info)} 个引用")

        # 统计结果字典
        stats = defaultdict(lambda: defaultdict(
            lambda: {'files': 0, 'lines_added': 0, 'lines_delete': 0, 'commits': 0}
        ))

        # 确定时间范围
        current_date = datetime.now()

        if start_date:
            # 使用指定的开始日期
            from datetime import datetime as dt
            start_dt = dt.strptime(start_date, '%Y-%m-%d')
            days_count = (current_date - start_dt).days + 1
        else:
            # 使用默认的最近 N 天
            start_dt = current_date - timedelta(days=days)
            days_count = days

        # 删除旧数据
        delete_sql = (
            f"DELETE FROM asset_codes_info "
            f"WHERE project_name = '{project_name}' "
            f"AND DATE >= '{start_dt.strftime('%Y-%m-%d')}'"
        )
        print(f"删除旧数据（从 {start_dt.strftime('%Y-%m-%d')} 开始）...")
        if execute_sql(cursor, delete_sql, None):
            connection.commit()
            print("旧数据删除成功")

        # 遍历所有提交
        print(f"正在统计提交记录（{start_dt.strftime('%Y-%m-%d')} 至 {current_date.strftime('%Y-%m-%d')}）...")
        commit_count = 0

        for commit in repo.iter_commits(current_branch):
            commit_date = datetime.fromtimestamp(commit.authored_date)

            # 判断是否在指定时间范围内
            if start_dt <= commit_date <= current_date:
                author = commit.author.name
                date_str = commit_date.strftime('%Y-%m-%d')

                # 统计改动文件数
                files_changed = len(commit.stats.files)
                stats[author][date_str]['files'] += files_changed

                # 统计新增代码行数
                lines_added = commit.stats.total['insertions']
                stats[author][date_str]['lines_added'] += lines_added

                # 统计删除代码行数
                lines_delete = commit.stats.total['deletions']
                stats[author][date_str]['lines_delete'] += lines_delete

                # 统计提交次数
                stats[author][date_str]['commits'] += 1
                commit_count += 1

        print(f"找到 {commit_count} 个有效提交")

        # 插入统计数据
        insert_sql = (
            "INSERT INTO asset_codes_info(date, effective_lines, lines_deleted, "
            "lines_added, files, user_name, project_name, up_times) "
            "VALUES(%s, %s, %s, %s, %s, %s, %s, %s)"
        )

        for author, dates in stats.items():
            for date_str, data in dates.items():
                effective_lines = data['lines_added'] - data['lines_delete']
                values = (
                    date_str,
                    effective_lines,
                    data['lines_delete'],
                    data['lines_added'],
                    data['files'],
                    author,
                    project_name,
                    data['commits']
                )

                if execute_sql(cursor, insert_sql, values):
                    print(
                        f"  [{date_str}] {author}: "
                        f"文件={data['files']}, 新增={data['lines_added']}, "
                        f"删除={data['lines_delete']}, 有效={effective_lines}, "
                        f"提交={data['commits']}"
                    )

        # 提交事务
        connection.commit()
        print(f"\n仓库 {project_name} 处理完成！")

    except Exception as e:
        print(f"处理仓库 {project_name} 时出现错误: {e}")


def generate_bar_chart_html(title, labels, data_values, data_name, chart_id):
    """
    生成柱状图 HTML 片段

    Args:
        title: 图表标题
        labels: X轴标签列表
        data_values: Y轴数据列表
        data_name: 数据名称
        chart_id: 图表ID

    Returns:
        str: HTML 字符串
    """
    labels_str = ', '.join([f"'{label}'" for label in labels])
    values_str = ', '.join(map(str, data_values))

    html = f'''
    <div class="chart-container">
        <canvas id="{chart_id}"></canvas>
    </div>
    <script>
        new Chart(document.getElementById("{chart_id}"), {{
            type: 'bar',
            data: {{
                labels: [{labels_str}],
                datasets: [{{
                    label: '{data_name}',
                    data: [{values_str}],
                    backgroundColor: 'rgba(54, 162, 235, 0.6)',
                    borderColor: 'rgba(54, 162, 235, 1)',
                    borderWidth: 1
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: false,
                plugins: {{
                    title: {{
                        display: true,
                        text: '{title}',
                        font: {{ size: 18 }}
                    }}
                }},
                scales: {{
                    y: {{
                        beginAtZero: true
                    }}
                }}
            }}
        }});
    </script>
    '''
    return html


def generate_html_report(analyses):
    """
    生成完整的 HTML 报告

    Args:
        analyses: 分析结果字典

    Returns:
        str: 完整的 HTML 内容
    """
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    tomorrow = (datetime.now() + timedelta(days=1)).strftime('%m月%d日')

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Git 代码统计报告</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            padding: 30px;
        }}
        h1 {{
            text-align: center;
            color: #333;
            margin-bottom: 10px;
        }}
        .timestamp {{
            text-align: center;
            color: #666;
            margin-bottom: 30px;
            font-size: 14px;
        }}
        .section {{
            margin-bottom: 40px;
        }}
        .section-title {{
            font-size: 24px;
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #667eea;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }}
        .grid-2 {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 20px;
        }}
        .grid-1 {{
            display: grid;
            grid-template-columns: 1fr;
            gap: 20px;
        }}
        .chart-card {{
            background: #f8f9fa;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .chart-container {{
            height: 400px;
            position: relative;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #667eea;
            color: white;
            font-weight: bold;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
        .rank {{
            font-weight: bold;
            color: #667eea;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Git 代码统计报告</h1>
        <p class="timestamp">生成时间: {timestamp}</p>

        <!-- 1. Top 10 统计 -->
        <div class="section">
            <h2 class="section-title">1. Top 10 代码贡献排行</h2>
            <div class="grid">
'''

    # Top 10 修改文件数
    html += '<div class="chart-card">'
    html += '<h3>Top 10 修改文件数</h3>'
    html += generate_bar_chart_html(
        '修改文件数排行',
        analyses['top10_files']['names'],
        analyses['top10_files']['values'],
        '文件数',
        'chart_files'
    )
    html += '<table>'
    html += '<tr><th>排名</th><th>姓名</th><th>修改文件数</th></tr>'
    for i, (name, count) in enumerate(zip(analyses['top10_files']['names'], analyses['top10_files']['values']), 1):
        html += f'<tr><td class="rank">{i}</td><td>{name}</td><td>{count}</td></tr>'
    html += '</table>'
    html += '</div>'

    # Top 10 提交次数
    html += '<div class="chart-card">'
    html += '<h3>Top 10 提交次数</h3>'
    html += generate_bar_chart_html(
        '提交次数排行',
        analyses['top10_commits']['names'],
        analyses['top10_commits']['values'],
        '提交次数',
        'chart_commits'
    )
    html += '<table>'
    html += '<tr><th>排名</th><th>姓名</th><th>提交次数</th></tr>'
    for i, (name, count) in enumerate(zip(analyses['top10_commits']['names'], analyses['top10_commits']['values']), 1):
        html += f'<tr><td class="rank">{i}</td><td>{name}</td><td>{count}</td></tr>'
    html += '</table>'
    html += '</div>'

    # Top 10 有效代码行数
    html += '<div class="chart-card">'
    html += '<h3>Top 10 有效代码行数</h3>'
    html += generate_bar_chart_html(
        '有效代码行数排行',
        analyses['top10_lines']['names'],
        analyses['top10_lines']['values'],
        '有效代码行数',
        'chart_lines'
    )
    html += '<table>'
    html += '<tr><th>排名</th><th>姓名</th><th>有效代码行数</th></tr>'
    for i, (name, count) in enumerate(zip(analyses['top10_lines']['names'], analyses['top10_lines']['values']), 1):
        html += f'<tr><td class="rank">{i}</td><td>{name}</td><td>{count}</td></tr>'
    html += '</table>'
    html += '</div>'

    html += '</div>'  # end grid

    # 2. 日期范围每天有效代码行数
    html += '''
        <div class="section">
            <h2 class="section-title">2. 每日有效代码行数趋势</h2>
            <div class="grid-1">
'''
    html += '<div class="chart-card">'
    html += generate_bar_chart_html(
        '每日有效代码行数',
        analyses['daily_range']['dates'],
        analyses['daily_range']['lines'],
        '有效代码行数',
        'chart_daily'
    )
    html += '</div>'
    html += '</div>'  # end grid-1

    # 3. 当天提交情况
    html += '''
        <div class="section">
            <h2 class="section-title">3. 当天代码提交情况</h2>
            <div class="grid-2">
'''
    html += '<div class="chart-card">'
    html += '<h3>今日总代码量排行</h3>'
    html += generate_bar_chart_html(
        '今日总代码量',
        analyses['today']['names'],
        analyses['today']['total_lines'],
        '总代码行数',
        'chart_today_lines'
    )
    html += '</div>'

    html += '<div class="chart-card">'
    html += '<h3>今日提交次数排行</h3>'
    html += generate_bar_chart_html(
        '今日提交次数',
        analyses['today']['names'],
        analyses['today']['commits'],
        '提交次数',
        'chart_today_commits'
    )
    html += '</div>'
    html += '</div>'  # end grid-2

    # 4. 当天完成任务情况表格
    html += '''
        <div class="section">
            <h2 class="section-title">4. 当天完成任务情况</h2>
            <div class="grid-1">
'''
    html += '<div class="chart-card">'
    html += '<table id="task-table">'
    html += '<tr><th style="width: 150px;">提交人</th><th>当天完成任务情况</th></tr>'

    # 为今天有提交的用户生成任务表格
    if analyses['today']['names']:
        for i, name in enumerate(analyses['today']['names'], 1):
            html += f'<tr>'
            html += f'<td class="rank">{i}. {name}</td>'
            html += '<td>'
            # 生成默认任务列表（可以根据实际情况调整）
            default_tasks = [
                "完成文化资产bug的整理",
                "完成文化资产一期bug的前后端AI修复",
                "完成文化资产个人app相关联调",
                "完成指导开发使用AI进行辅助编程"
            ]
            for j, task in enumerate(default_tasks, 1):
                html += f'{j}.完成{task}（{tomorrow}完成）<br>'
            html += '</td>'
            html += '</tr>'
    else:
        html += '<tr><td colspan="2">暂无今日提交记录</td></tr>'

    html += '</table>'
    html += '</div>'
    html += '</div>'  # end grid-1

    # 5. huangCheng 每日提交统计
    html += '''
        <div class="section">
            <h2 class="section-title">5. huangCheng 15天每日提交统计</h2>
            <div class="grid">
'''
    # 5.1 huangCheng 每日有效代码行数
    html += '<div class="chart-card">'
    html += '<h3>每日有效代码行数</h3>'
    html += generate_bar_chart_html(
        'huangCheng 每日有效代码行数',
        analyses['huangCheng']['dates'],
        analyses['huangCheng']['lines'],
        '有效代码行数',
        'chart_huang_lines'
    )
    html += '</div>'

    # 5.2 huangCheng 每日提交次数
    html += '<div class="chart-card">'
    html += '<h3>每日提交次数</h3>'
    html += generate_bar_chart_html(
        'huangCheng 每日提交次数',
        analyses['huangCheng']['dates'],
        analyses['huangCheng']['commits'],
        '提交次数',
        'chart_huang_commits'
    )
    html += '</div>'

    # 5.3 huangCheng 每日提交文件数
    html += '<div class="chart-card">'
    html += '<h3>每日提交文件数</h3>'
    html += generate_bar_chart_html(
        'huangCheng 每日提交文件数',
        analyses['huangCheng']['dates'],
        analyses['huangCheng']['files'],
        '文件数',
        'chart_huang_files'
    )
    html += '</div>'

    html += '</div>'  # end grid

    # 添加 huangCheng 详细数据表格
    html += '<div class="grid-1">'
    html += '<div class="chart-card">'
    html += '<h3>huangCheng 每日提交详情</h3>'
    html += '<table>'
    html += '<tr><th>日期</th><th>有效代码行数</th><th>提交次数</th><th>提交文件数</th></tr>'

    if analyses['huangCheng']['dates']:
        for i in range(len(analyses['huangCheng']['dates'])):
            html += f'<tr><td>{analyses["huangCheng"]["dates"][i]}</td><td>{analyses["huangCheng"]["lines"][i]}</td><td>{analyses["huangCheng"]["commits"][i]}</td><td>{analyses["huangCheng"]["files"][i]}</td></tr>'
    else:
        html += '<tr><td colspan="4">暂无 huangCheng 的提交记录</td></tr>'

    html += '</table>'
    html += '</div>'
    html += '</div>'  # end grid-1
    html += '</div>'  # end section

    html += '''
            </div>
        </div>
    </div>
</body>
</html>
'''
    return html


def analyze_data(cursor, start_date=None, days=15):
    """
    从数据库分析统计数据

    Args:
        cursor: 数据库游标
        start_date: 统计开始日期，格式为 'YYYY-MM-DD'，如果为 None 则使用 days 参数
        days: 统计最近 N 天的数据（仅在 start_date 为 None 时生效）

    Returns:
        dict: 分析结果
    """
    analyses = {
        'top10_files': {'names': [], 'values': []},
        'top10_commits': {'names': [], 'values': []},
        'top10_lines': {'names': [], 'values': []},
        'daily_range': {'dates': [], 'lines': []},
        'today': {'names': [], 'total_lines': [], 'commits': []},
        'huangCheng': {
            'dates': [],
            'lines': [],
            'commits': [],
            'files': []
        }
    }

    # 确定时间范围
    if start_date:
        date_condition = f"DATE >= '{start_date}'"
    else:
        date_condition = f"DATE >= DATE_FORMAT(DATE_SUB(CURDATE(), INTERVAL {days} DAY), '%Y-%m-%d')"

    # 1. Top 10 修改文件数
    sql_files = f"""
        SELECT user_name, SUM(files) as total_files
        FROM asset_codes_info
        WHERE {date_condition}
        GROUP BY user_name
        ORDER BY total_files DESC
        LIMIT 10
    """
    cursor.execute(sql_files)
    for row in cursor.fetchall():
        analyses['top10_files']['names'].append(row[0])
        analyses['top10_files']['values'].append(row[1])

    # 2. Top 10 提交次数
    sql_commits = f"""
        SELECT user_name, SUM(up_times) as total_commits
        FROM asset_codes_info
        WHERE {date_condition}
        GROUP BY user_name
        ORDER BY total_commits DESC
        LIMIT 10
    """
    cursor.execute(sql_commits)
    for row in cursor.fetchall():
        analyses['top10_commits']['names'].append(row[0])
        analyses['top10_commits']['values'].append(row[1])

    # 3. Top 10 有效代码行数
    sql_lines = f"""
        SELECT user_name, SUM(effective_lines) as total_lines
        FROM asset_codes_info
        WHERE {date_condition}
        GROUP BY user_name
        ORDER BY total_lines DESC
        LIMIT 10
    """
    cursor.execute(sql_lines)
    for row in cursor.fetchall():
        analyses['top10_lines']['names'].append(row[0])
        analyses['top10_lines']['values'].append(row[1])

    # 4. 指定日期范围每天有效代码行数
    sql_daily = f"""
        SELECT DATE, SUM(effective_lines) as total_lines
        FROM asset_codes_info
        WHERE {date_condition}
        GROUP BY DATE
        ORDER BY DATE ASC
    """
    cursor.execute(sql_daily)
    for row in cursor.fetchall():
        date_str = row[0].strftime('%m-%d') if hasattr(row[0], 'strftime') else str(row[0])[-5:]
        analyses['daily_range']['dates'].append(date_str)
        analyses['daily_range']['lines'].append(row[1])

    # 5. 当天代码提交情况
    sql_today = """
        SELECT user_name, SUM(lines_added) as total_lines, SUM(up_times) as commits
        FROM asset_codes_info
        WHERE DATE = CURDATE()
        GROUP BY user_name
        ORDER BY total_lines DESC
    """
    cursor.execute(sql_today)
    for row in cursor.fetchall():
        analyses['today']['names'].append(row[0])
        analyses['today']['total_lines'].append(row[1])
        analyses['today']['commits'].append(row[2])

    # 6. huangCheng 每日提交统计
    sql_huangCheng = f"""
        SELECT DATE, SUM(effective_lines) as total_lines, SUM(up_times) as commits, SUM(files) as total_files
        FROM asset_codes_info
        WHERE {date_condition}
        AND user_name = 'huangCheng'
        GROUP BY DATE
        ORDER BY DATE ASC
    """
    cursor.execute(sql_huangCheng)
    for row in cursor.fetchall():
        date_str = row[0].strftime('%m-%d') if hasattr(row[0], 'strftime') else str(row[0])[-5:]
        analyses['huangCheng']['dates'].append(date_str)
        analyses['huangCheng']['lines'].append(row[1])
        analyses['huangCheng']['commits'].append(row[2])
        analyses['huangCheng']['files'].append(row[3])

    return analyses


def main(start_date=None, days=7, analyze_days=15):
    """
    主函数

    Args:
        start_date: 统计开始日期，格式为 'YYYY-MM-DD'，如果为 None 则使用 days 参数
        days: 统计最近 N 天的提交（仅在 start_date 为 None 时生效）
        analyze_days: 分析报告中的统计天数（仅在 start_date 为 None 时生效）
    """
    # 建立数据库连接
    try:
        print("正在连接数据库...")
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        print("数据库连接成功！")
    except mysql.connector.Error as e:
        print(f"数据库连接失败: {e}")
        return

    # 处理所有仓库
    total_projects = len(REPOSITORIES)

    for idx, repo_config in enumerate(REPOSITORIES, 1):
        print(f"\n\n{'#'*60}")
        print(f"进度: {idx}/{total_projects}")
        print(f"{'#'*60}")

        process_repository(
            repo_config['path'],
            repo_config['project_name'],
            cursor,
            connection,
            start_date=start_date,
            days=days
        )

    # 分析数据并生成报告
    print(f"\n\n{'#'*60}")
    print("开始分析数据...")
    print(f"{'#'*60}")

    try:
        analyses = analyze_data(cursor, start_date=start_date, days=analyze_days)

        # 生成 HTML 报告
        html_content = generate_html_report(analyses)

        # 保存 HTML 文件
        filename = f"git_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(OUTPUT_DIR, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)

        print(f"\n报告已生成: {filepath}")
        print(f"请用浏览器打开该文件查看统计图表")

    except Exception as e:
        print(f"分析数据时出现错误: {e}")

    # 关闭连接
    if cursor:
        cursor.close()
    if connection and connection.is_connected():
        connection.close()
        print("\n数据库连接已关闭")

    print(f"\n{'#'*60}")
    print("所有仓库处理完成！")
    print(f"{'#'*60}")


if __name__ == "__main__":
    main()