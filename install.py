"""Link selected skills from this checkout. Requires Python 3.9+."""
import argparse
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
HOME = Path.home()
CLIENTS = {
    "claude": HOME / ".claude/skills",
    "gemini": HOME / ".gemini/config/skills",
    "omp": HOME / ".omp/agent/skills",
    "codex": Path(os.environ.get("CODEX_HOME") or HOME / ".codex") / "skills",
}
SKILLS = ("issue-relay", "issue-review", "daily-dispatch", "task-verify")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clients", nargs="+", choices=CLIENTS, required=True)
    parser.add_argument("--skills", nargs="+", choices=SKILLS, default=SKILLS)
    parser.add_argument("--update", action="store_true")
    args = parser.parse_args()
    links = {}
    for client in args.clients:
        for name in args.skills:
            source = ROOT / "skills" / name
            target = CLIENTS[client] / name
            if os.path.lexists(target):
                if not target.is_symlink() or target.resolve() != source:
                    parser.error(f"保留已有路径，取消安装 {target}")
            else:
                links[target] = source

    if args.update:
        if git("rev-parse", "--show-toplevel") != str(ROOT) or git("status", "--porcelain"):
            parser.error("请使用干净的独立仓库")
        if git("branch", "--show-current") != "main":
            parser.error("仅支持 main 分支更新")
        git("fetch", "origin", "main")
        git("merge-base", "--is-ancestor", "HEAD", "FETCH_HEAD")
        git("merge", "--ff-only", "FETCH_HEAD")

    for name in args.skills:
        folder = ROOT / "skills" / name
        entry = folder / "SKILL.md"
        if folder.resolve() != folder or entry.is_symlink() or not entry.is_file():
            parser.error(f"技能源异常 {folder}")
    for target, source in links.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(source, target_is_directory=True)
        print(target)
    print(f"新增 {len(links)} 个链接")


if __name__ == "__main__":
    main()
