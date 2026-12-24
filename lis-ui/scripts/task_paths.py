"""Keep all execution outputs in the caller's task workspace, outside the skill."""
import os
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent


def task_root():
    root = Path(os.environ.get('LIS_TASK_ROOT', str(Path.cwd()))).resolve()
    if root.is_relative_to(SKILL_ROOT):
        raise ValueError('Run from a task directory or set LIS_TASK_ROOT outside the skill directory')
    return root


def task_output(path=None, *parts):
    if path is None:
        out = task_root() / 'artifacts' / 'lis-ui'
        out = out.joinpath(*parts)
    else:
        candidate = Path(path)
        out = candidate if candidate.is_absolute() else task_root() / candidate
    out = out.resolve()
    if out.is_relative_to(SKILL_ROOT):
        raise ValueError('Runtime outputs must be outside the skill directory: ' + str(out))
    return out
