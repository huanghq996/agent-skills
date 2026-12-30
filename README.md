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

## 新机配置

建议把 issue-relay 和 issue-review 装到同一客户端。前者负责调度，后者在独立会话审查。若分开安装，向审查会话提供本仓库的 [审查入口](skills/issue-review/SKILL.md) 和 [报告模板](skills/issue-review/references/report.md)。日报派发与单项验证可以单独选装，沿用原有目录。

默认按 [手动交接](skills/issue-relay/references/runtime.md) 工作，无需专用启动器。监工读取 JSON，安装器只管理软链。新任务默认审查 5 轮（含首轮），通过即停，第 5 轮仍未通过则暂停。可用 `rounds` 覆盖，续跑保留原上限和轮次。要调整路径、并发、轮数或各角色工具、模型、强度，可在安装后复制示例再编辑。本地设置保留在检出目录外，以下命令不覆盖已有配置。

```sh
cfg="${XDG_CONFIG_HOME:-$HOME/.config}/issue-relay"
mkdir -p "$cfg" && cp -n "$HOME/agent-skills/skills/issue-relay/assets/config.example.json" "$cfg/config.json"
```

仅填写本地已安装且验证过的工具，服务凭据留在客户端。配置不能授权派发、收费、合并或部署。手动模式可直接复制 [八步提示词与示例](skills/issue-relay/references/prompts.md)，按 [工作树流程](skills/issue-relay/references/parallel-worktrees.md) 执行。没有独立会话时不要让实现者自审。

例如「按当前需求 issues 推进，先列缺少的授权，逐票汇报，整体通过后等我批准合并」。中断后说「继续推进」，提供原需求路径。旧版链接使用上面的更新命令即可，缺失日志字段先从 Git 和原会话补证。此版本不附带私有启动器、看板连接或数据库环境。
