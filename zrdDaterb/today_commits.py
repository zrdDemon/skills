"""
Git 两天提交查询工具
查询指定仓库昨天和今天的提交记录，按作者分组显示
"""
from datetime import datetime, timedelta
from git import Repo
import os


# Git 仓库配置
REPO_PATH = r'F:\claude\dam-cloud'

# 报告输出目录
REPORT_DIR = r'C:\Users\Administrator\.claude\skills\zrdDaterb\reports'


def get_today_commits(repo_path):
    """
    获取昨天和今天的提交记录

    Args:
        repo_path: Git 仓库路径

    Returns:
        dict: 按作者分组的提交消息
    """
    print(f"正在查询仓库: {repo_path}")
    print("=" * 60)

    try:
        # 初始化仓库
        repo = Repo(repo_path)
        current_branch = repo.active_branch.name
        print(f"当前分支: {current_branch}\n")

        # 获取时间范围（昨天和今天）
        current_date = datetime.now()
        today_start = current_date.replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = current_date.replace(hour=23, minute=59, second=59, microsecond=999999)

        # 昨天的时间范围
        yesterday = current_date - timedelta(days=1)
        yesterday_start = yesterday.replace(hour=0, minute=0, second=0, microsecond=0)
        yesterday_end = yesterday.replace(hour=23, minute=59, second=59, microsecond=999999)

        print(f"查询时间范围:")
        print(f"  昨天: {yesterday_start.strftime('%Y-%m-%d %H:%M:%S')} ~ {yesterday_end.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  今天: {today_start.strftime('%Y-%m-%d %H:%M:%S')} ~ {today_end.strftime('%Y-%m-%d %H:%M:%S')}")
        print()

        # 按作者分组的提交消息
        author_commits = {}

        # 遍历所有提交
        commit_count = 0
        for commit in repo.iter_commits(current_branch):
            commit_date = datetime.fromtimestamp(commit.authored_date)

            # 判断是否在昨天或今天
            if (yesterday_start <= commit_date <= today_end) :
                author = commit.author.name
                message = commit.message.strip()

                if author not in author_commits:
                    author_commits[author] = []

                author_commits[author].append({
                    'message': message,
                    'time': commit_date.strftime('%H:%M:%S'),
                    'date': commit_date.strftime('%Y-%m-%d'),
                    'hash': commit.hexsha[:8]
                })
                commit_count += 1

        print(f"找到 {commit_count} 个提交记录")
        print("=" * 60)

        return author_commits

    except Exception as e:
        print(f"查询仓库时出现错误: {e}")
        return {}


def save_report_to_file(author_commits):
    """
    将日报内容保存到文件，按作者分组输出

    Args:
        author_commits: 按作者分组的提交记录

    Returns:
        str: 保存的文件路径
    """
    if not author_commits:
        print("\n昨天和今天没有提交记录。")
        return None

    # 确保报告目录存在
    os.makedirs(REPORT_DIR, exist_ok=True)

    # 获取明天的日期（用于日报格式）
    tomorrow = datetime.now() + timedelta(days=1)
    tomorrow_date = tomorrow.strftime('%m月%d日')
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'日报_{timestamp}.txt'
    filepath = os.path.join(REPORT_DIR, filename)

    # 按作者排序（中文拼音排序）
    sorted_authors = sorted(author_commits.keys(), key=lambda x: x.encode('gbk') if isinstance(x, str) else x)

    with open(filepath, 'w', encoding='utf-8') as f:
        for author in sorted_authors:
            commits = author_commits[author]

            # 写入作者名称作为分组标题
            f.write(f"{author}\n")

            # 限制最多显示8条
            for i, commit in enumerate(commits[:8], 1):
                message = commit['message']

                # 提取完整消息内容作为第一行，包括提交前缀
                first_line = message.split('\n')[0].strip()

                # 清理常见的提交前缀
                clean_message = first_line
                for prefix in ['feat:', 'fix:', 'docs:', 'style:', 'refactor:', 'test:', 'chore:', 'build:', 'ci:']:
                    if clean_message.lower().startswith(prefix):
                        clean_message = clean_message[len(prefix):].strip()
                        break

                # 移除模块前缀（如(digital):、(cultureAsset):等）
                for module_prefix in ['(digital):', '(cultureAsset):', '(cultureasset):', '(culture-asset):', '(product):', '(trade):', '(dal):', '(vo):', '(readme):']:
                    if clean_message.lower().startswith(module_prefix.lower()):
                        clean_message = clean_message[len(module_prefix):].strip()
                        break

                f.write(f"{i}.完成{clean_message}({tomorrow_date}完成)\n")

    print(f"\n日报已保存到: {filepath}")
    return filepath


def format_commits_display(author_commits):
    """
    格式化显示提交记录

    Args:
        author_commits: 按作者分组的提交记录
    """
    if not author_commits:
        print("\n昨天和今天没有提交记录。")
        return

    # 获取明天的日期（用于日报格式）
    tomorrow = datetime.now() + timedelta(days=1)
    tomorrow_date = tomorrow.strftime('%m月%d日')
    print(f"\n日报格式 ({tomorrow_date}):\n")
    print("=" * 60)

    # 按作者排序（中文拼音排序）
    sorted_authors = sorted(author_commits.keys(), key=lambda x: x.encode('gbk') if isinstance(x, str) else x)

    for author in sorted_authors:
        print(f"\n{author}:")
        commits = author_commits[author]

        # 限制最多显示8条
        for i, commit in enumerate(commits[:8], 1):
            message = commit['message']
            # 清理常见的提交前缀
            clean_message = message
            for prefix in ['feat:', 'fix:', 'docs:', 'style:', 'refactor:', 'test:', 'chore:', 'build:', 'ci:']:
                if clean_message.lower().startswith(prefix):
                    clean_message = clean_message[len(prefix):].strip()
                    break

            # 限制长度
            if len(clean_message) > 30:
                clean_message = clean_message[:30] + '...'

            print(f"  {i}.完成{clean_message}({tomorrow_date}完成)")

        # 如果超过8条，显示提示
        if len(commits) > 8:
            print(f"  ... (还有 {len(commits) - 8} 条未显示)")

    print("\n" + "=" * 60)


def format_detailed_display(author_commits):
    """
    格式化详细显示（包含时间和hash）

    Args:
        author_commits: 按作者分组的提交记录
    """
    if not author_commits:
        return

    print("\n\n详细记录:\n")
    print("=" * 60)

    sorted_authors = sorted(author_commits.keys(), key=lambda x: x.encode('gbk') if isinstance(x, str) else x)

    for author in sorted_authors:
        print(f"\n【{author}】")
        for commit in author_commits[author]:
            print(f"  [{commit['time']}] {commit['hash']} - {commit['message']}")

    print("\n" + "=" * 60)


def main():
    """主函数"""
    print("=" * 60)
    print("Git 两天提交查询工具")
    print("=" * 60)
    print()

    # 查询昨天和今天的提交
    author_commits = get_today_commits(REPO_PATH)

    # 保存到文件
    save_report_to_file(author_commits)

    # 格式化显示
    format_commits_display(author_commits)

    # 显示详细信息
    format_detailed_display(author_commits)


if __name__ == "__main__":
    main()
