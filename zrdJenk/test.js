const zrdJenk = require('./index.js');

async function main() {
  // 从命令行参数获取输入
  const args = process.argv.slice(2);

  const input = {
    project: args[0] || 'hj_site1',
    branch: args[1] || 'dev',
    wait: args.includes('--wait')
  };

  const result = await zrdJenk(input);
  console.log(JSON.stringify(result, null, 2));
}

main().catch(console.error);