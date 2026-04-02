/**
 * zrdDaterb - Daily Work Summary Generator
 * Generates formatted daily reports from git commits across multiple repositories
 * Uses Python script to query commits from each repository
 * Outputs to Excel file with tasks merged in one cell with line breaks
 */

const { execSync } = require('child_process');
const path = require('path');
const fs = require('fs');

// Configuration
const repos = [
    { path: 'F:\\claude\\dam-cloud', name: 'dam-cloud' },
    { path: 'F:\\claude\\dam_cloud_web1', name: 'dam_cloud_web1' },
    { path: 'F:\\claude\\hy_cultural_assets', name: 'hy_cultural_assets' },
    { path: 'F:\\claude\\hj_site1', name: 'hj_site1' }
];

const MAX_ITEMS_PER_PERSON = 8;
const SCRIPT_DIR = __dirname;
const OUTPUT_DIR = path.join(SCRIPT_DIR, 'reports');

// Ensure output directory exists
if (!fs.existsSync(OUTPUT_DIR)) {
    fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

/**
 * Get tomorrow's date in "X月X日" format
 */
function getTomorrowDate() {
    const tomorrow = new Date();
    tomorrow.setDate(tomorrow.getDate() + 1);
    const month = tomorrow.getMonth() + 1;
    const day = tomorrow.getDate();
    return `${month}月${day}日`;
}

/**
 * Execute Python script for a specific repository and return formatted output
 */
function queryRepoCommits(repoConfig) {
    const { path: repoPath, name } = repoConfig;

    console.log(`\n查询仓库: ${name} (${repoPath})`);

    try {
        const tempScriptPath = path.join(SCRIPT_DIR, 'temp_query.py');

        const pythonCode = `
import sys
import io
# Set UTF-8 encoding for output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

sys.path.insert(0, r'${SCRIPT_DIR}')

from datetime import datetime, timedelta
from git import Repo

repo_path = r'${repoPath}'

try:
    repo = Repo(repo_path)
    current_branch = repo.active_branch.name

    current_date = datetime.now()
    today_start = current_date.replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = current_date.replace(hour=23, minute=59, second=59, microsecond=999999)

    author_commits = {}

    for commit in repo.iter_commits(current_branch):
        commit_date = datetime.fromtimestamp(commit.authored_date)

        if today_start <= commit_date <= today_end:
            author = commit.author.name
            message = commit.message.strip()

            if author not in author_commits:
                author_commits[author] = []

            author_commits[author].append(message)

    # Output in parseable format: author|message
    print('===RESULT_START===')
    for author, messages in author_commits.items():
        for msg in messages:
            clean_msg = msg.replace('\\n', ' ').replace('\\r', ' ').strip()
            print(f"{author}|{clean_msg}")
    print('===RESULT_END===')

except Exception as e:
    print(f"ERROR: {e}", file=sys.stderr)
`;

        fs.writeFileSync(tempScriptPath, pythonCode, 'utf-8');

        const output = execSync(`chcp 65001 > nul && python "${tempScriptPath}"`, {
            encoding: 'utf-8',
            windowsHide: true
        });

        try {
            fs.unlinkSync(tempScriptPath);
        } catch (e) {
            // Ignore cleanup errors
        }

        const lines = output.split('\n');
        const commits = [];
        let inResult = false;

        for (const line of lines) {
            if (line.includes('===RESULT_START===')) {
                inResult = true;
                continue;
            }
            if (line.includes('===RESULT_END===')) {
                break;
            }
            if (inResult && line.includes('|')) {
                commits.push(line);
            }
        }

        console.log(`  找到 ${commits.length} 条提交记录`);
        return commits;

    } catch (error) {
        console.warn(`  查询失败: ${error.message}`);
        return [];
    }
}

/**
 * Parse commit message to extract work item
 */
function parseWorkItem(message) {
    // Remove common prefixes like feat(xxx):, fix:, etc.
    let cleaned = message
        .replace(/^(feat|fix|docs|style|refactor|test|chore|build|ci|perf)(\(.+\))?\s*:\s*/i, '')
        .replace(/^[Mm]erge\s+(.+)?/, '')
        .replace(/^\d+\.\s*/, '')
        .trim();

    // Remove extra whitespace
    cleaned = cleaned.replace(/\s+/g, ' ');

    // Filter out meaningless messages
    const meaninglessPatterns = [
        /^代码提交$/,
        /^提交$/,
        /^合并$/,
        /^merge/i,
        /^update$/i,
        /^无$/,
        /^\s*$/
    ];

    for (const pattern of meaninglessPatterns) {
        if (pattern.test(cleaned)) {
            return null; // Return null to filter out
        }
    }

    // Limit to 50 characters
    if (cleaned.length > 50) {
        cleaned = cleaned.substring(0, 50);
        // Try to cut at a space or punctuation
        const lastSpace = Math.max(
            cleaned.lastIndexOf(' '),
            cleaned.lastIndexOf('，'),
            cleaned.lastIndexOf(','),
            cleaned.lastIndexOf('。')
        );
        if (lastSpace > 20) {
            cleaned = cleaned.substring(0, lastSpace);
        }
    }

    return cleaned || null;
}

/**
 * Format work item as "序号.完成XX(X月XX日完成)"
 */
function formatWorkItem(item, index, dateStr) {
    return `${index}.完成${item}(${dateStr}完成)`;
}

/**
 * Generate TXT file with the daily report
 */
function generateTxtReport(authorCommits, tomorrowDate) {
    // Build the report content
    let content = '='.repeat(50) + '\n';
    content += `日报 (${tomorrowDate})\n`;
    content += '='.repeat(50) + '\n\n';

    if (authorCommits.size === 0) {
        content += '今天没有提交记录。\n';
    } else {
        // Sort authors alphabetically (Chinese pinyin)
        const sortedAuthors = Array.from(authorCommits.entries()).sort((a, b) =>
            a[0].localeCompare(b[0], 'zh-CN')
        );

        for (const [author, items] of sortedAuthors) {
            content += `${author}:\n`;

            // Limit to MAX_ITEMS_PER_PERSON
            const displayItems = items.slice(0, MAX_ITEMS_PER_PERSON);

            for (let i = 0; i < displayItems.length; i++) {
                content += `  ${formatWorkItem(displayItems[i], i + 1, tomorrowDate)}\n`;
            }

            // Show overflow indicator
            if (items.length > MAX_ITEMS_PER_PERSON) {
                content += `  ... (还有 ${items.length - MAX_ITEMS_PER_PERSON} 条未显示)\n`;
            }

            content += '\n';
        }

        const totalTasks = Array.from(authorCommits.values()).reduce((sum, items) => sum + items.length, 0);
        content += '='.repeat(50) + '\n';
        content += `统计: 共 ${sortedAuthors.length} 位作者，${totalTasks} 条任务\n`;
    }

    // Generate filename with timestamp
    const now = new Date();
    const dateStr = now.toISOString().slice(0, 10).replace(/-/g, '');
    const timeStr = now.toTimeString().slice(0, 8).replace(/:/g, '');
    const filename = `日报_${dateStr}_${timeStr}.txt`;
    const filepath = path.join(OUTPUT_DIR, filename);

    // Write file with UTF-8 encoding
    fs.writeFileSync(filepath, content, 'utf-8');

    return filepath;
}

/**
 * Generate daily report
 */
function generateDailyReport() {
    const tomorrowDate = getTomorrowDate();
    const authorCommits = new Map();

    console.log('=== zrdDaterb Daily Report Generator ===');
    console.log('使用 Python 脚本查询各仓库提交记录...\n');

    // Query each repository using Python script
    console.log('Step 1: 查询各仓库提交记录');
    console.log('='.repeat(50));

    for (const repo of repos) {
        const commits = queryRepoCommits(repo);

        // Parse commits and group by author
        for (const commit of commits) {
            const parts = commit.split('|');
            if (parts.length < 2) continue;

            const author = parts[0];
            const message = parts.slice(1).join('|').trim();

            if (!author || !message) continue;

            if (!authorCommits.has(author)) {
                authorCommits.set(author, []);
            }

            const workItem = parseWorkItem(message);
            // Only add meaningful work items (not null)
            if (workItem) {
                // Avoid duplicates
                if (!authorCommits.get(author).includes(workItem)) {
                    authorCommits.get(author).push(workItem);
                }
            }
        }
    }

    console.log('\n' + '='.repeat(50));
    console.log('Step 2: 生成日报\n');

    // Display the report in console
    console.log('='.repeat(50));
    console.log(`日报 (${tomorrowDate})`);
    console.log('='.repeat(50));
    console.log();

    if (authorCommits.size === 0) {
        console.log('今天没有提交记录。');
        return;
    }

    // Sort authors alphabetically (Chinese pinyin)
    const sortedAuthors = Array.from(authorCommits.entries()).sort((a, b) =>
        a[0].localeCompare(b[0], 'zh-CN')
    );

    for (const [author, items] of sortedAuthors) {
        console.log(`${author}:`);

        // Limit to MAX_ITEMS_PER_PERSON
        const displayItems = items.slice(0, MAX_ITEMS_PER_PERSON);

        for (let i = 0; i < displayItems.length; i++) {
            console.log(`  ${formatWorkItem(displayItems[i], i + 1, tomorrowDate)}`);
        }

        // Show overflow indicator
        if (items.length > MAX_ITEMS_PER_PERSON) {
            console.log(`  ... (还有 ${items.length - MAX_ITEMS_PER_PERSON} 条未显示)`);
        }

        console.log();
    }

    console.log('='.repeat(50));

    // Generate TXT file
    console.log('\nStep 3: 生成 TXT 文件');
    console.log('='.repeat(50));

    const txtFile = generateTxtReport(authorCommits, tomorrowDate);
    console.log(`\nTXT 文件已生成: ${txtFile}`);

    const totalTasks = Array.from(authorCommits.values()).reduce((sum, items) => sum + items.length, 0);
    console.log(`\n统计: 共 ${sortedAuthors.length} 位作者，${totalTasks} 条任务`);
}

// Run if executed directly
if (require.main === module) {
    generateDailyReport();
}

module.exports = {
    generateDailyReport,
    getTomorrowDate,
    parseWorkItem,
    formatWorkItem,
    queryRepoCommits,
    generateTxtReport
};
