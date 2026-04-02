const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

/**
 * zrdJenk - Jenkins 构建触发工具
 * 支持动态传入项目名称和分支参数
 */

// 默认配置路径
const CONFIG_PATH = 'F:/claude/zrdTool/jenkins_config.py';
const CLIPATH = 'F:/claude/zrdTool/jenkins_cli.py';

// 项目配置映射
const PROJECTS = {
  'ai-server25': { job_path: 'job/ai-server25', default_branch: 'dev' },
  'hj_site1': { job_path: 'job/hj_site1', default_branch: 'dev' },
  'hj_com': { job_path: 'job/hj_com', default_branch: 'dev' }
};

/**
 * 触发 Jenkins 构建
 * @param {Object} options - 构建选项
 * @param {string} options.project - 项目名称
 * @param {string} options.branch - 分支名称
 * @param {boolean} options.wait - 是否等待构建完成
 * @param {Object} options.params - 额外参数
 */
async function zrdJenk(input) {
  console.log('🔧 运行技能: zrdJenk - Jenkins 构建触发工具');

  try {
    // 解析输入参数
    const project = input.project || input.projectName;
    const branch = input.branch || input.branchName || 'dev';
    const wait = input.wait || false;
    const params = input.params || {};

    if (!project) {
      return {
        success: false,
        message: '❌ 项目名称不能为空！',
        error: 'Project name is required'
      };
    }

    console.log(`正在触发 Jenkins 构建...`);
    console.log(`  项目: ${project}`);
    console.log(`  分支: ${branch}`);
    console.log(`  等待完成: ${wait ? '是' : '否'}`);

    // 构建命令参数
    let args = [project, branch];

    if (wait) {
      args.push('--wait');
    }

    // 添加额外参数
    Object.keys(params).forEach(key => {
      args.push('--param');
      args.push(`${key}=${params[key]}`);
    });

    // 使用 Python 执行 jenkins_cli.py
    return await runJenkinsCLI(args);

  } catch (error) {
    console.error('❌ 触发 Jenkins 构建失败:', error);
    return {
      success: false,
      message: `❌ 触发 Jenkins 构建失败: ${error.message}`,
      error: error
    };
  }
}

/**
 * 执行 jenkins_cli.py
 */
function runJenkinsCLI(args) {
  return new Promise((resolve) => {
    const pythonPath = 'python';
    const cliPath = CLIPATH;

    console.log(`执行命令: ${pythonPath} ${cliPath} ${args.join(' ')}`);

    const child = spawn(pythonPath, [cliPath, ...args], {
      stdio: ['pipe', 'pipe', 'pipe'],
      env: { ...process.env, PYTHONIOENCODING: 'utf-8' }
    });

    let output = '';
    let errorOutput = '';

    child.stdout.on('data', (data) => {
      const msg = data.toString();
      output += msg;
      console.log(msg);
    });

    child.stderr.on('data', (data) => {
      errorOutput += data.toString();
      console.error(data.toString());
    });

    child.on('close', (code) => {
      if (code === 0) {
        resolve({
          success: true,
          message: '✅ Jenkins 构建已成功触发！',
          output: output
        });
      } else {
        resolve({
          success: false,
          message: `❌ Jenkins 构建触发失败 (退出码: ${code})`,
          error: errorOutput
        });
      }
    });

    child.on('error', (err) => {
      resolve({
        success: false,
        message: `❌ 执行命令失败: ${err.message}`,
        error: err.message
      });
    });
  });
}

// 导出函数
module.exports = zrdJenk;
module.exports.runJenkinsCLI = runJenkinsCLI;