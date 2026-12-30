# 中文工作流技能

| 技能 | 用途 |
| --- | --- |
| issue-relay | 按依赖派发开发，断点续跑，控制合并授权 |
| issue-review | 按验收项审查，修复后只复查相关变更 |
| daily-dispatch | 从日报拆任务，去重并恢复积压 |
| task-verify | 核验单个问题，记录判据和复现步骤 |

前两项和后两项分别推荐成对安装。技能只提供流程说明。请在项目本地配置路径、执行者和资源权限，不要提交密钥。派发需要客户端支持隔离会话和相应授权。

## 安装与更新

需要 Git、Python 3.9+ 和支持软链的系统。首次安装运行

```sh
git clone --branch main https://github.com/huanghq996/agent-skills.git "$HOME/agent-skills" && python3 "$HOME/agent-skills/install.py" --clients claude omp --skills issue-relay issue-review
```

更新用同一份检出。以下命令会快进整个仓库，所有已链接技能同步更新。

```sh
python3 "$HOME/agent-skills/install.py" --update --clients claude omp --skills issue-relay issue-review
```

可选客户端 claude、omp、gemini、codex。省略 --skills 安装全部。默认目录依次为 ~/.claude/skills、~/.omp/agent/skills、~/.gemini/config/skills、~/.codex/skills。Codex 支持 CODEX_HOME。

已有同源链接会跳过，其他同名路径会中止安装。已有私人版本的机器保留原来源，按需只选缺少的技能。不要移动已链接的仓库。更新前检查 origin 来源和变更，保留本地修改时更新会停止。新会话中检查技能是否可见。
