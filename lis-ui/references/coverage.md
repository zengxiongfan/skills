# 交互经验与任务验证

技能只保留交互类型清单和精炼历史经验，不保存每次运行的原始证据、截图或生成的页面库存。`scripts/coverage.json` 中的 `documented` 表示已有历史样本经验，不等于当前环境验收通过；摘要见 [历史验证经验](validation.md)。

从任务根目录调用脚本（下列 `<技能目录>` 替换为实际安装路径）：

```powershell
python <技能目录>/scripts/coverage_registry.py status
python <技能目录>/scripts/coverage_registry.py record code <本任务证据文件> --note <步骤与实际回填结果>
python <技能目录>/scripts/coverage_registry.py --registry artifacts/lis-ui/coverage.json status
python <技能目录>/scripts/coverage_registry.py --registry artifacts/lis-ui/coverage.json audit-evidence
```

`record` 默认写入 `<任务根目录>/artifacts/lis-ui/coverage.json`，将原始证据复制到同一任务记录的 `evidence/` 并保存相对路径。`build <本任务菜单范围文件>` 也默认写在任务目录，生成的逐页面候选库存不进入技能 Git。

`status` 不指定 registry 时读取技能知识清单；指定任务 registry 时检查该任务验证。`--require-complete` 要求所有类型 verified 或有证据的 not_applicable，documented、blocked 和 not_executed 不算通过；只有显式加 `--instances` 才同时检查逐页面候选。类型通过不代表所有调用页面都通过。

当前验收口径为所有交互形式稳定可操作，每类在真实页面验证，不是逐页逐控件逐业务状态全部实测。不能把源码候选、HTTP 200、按钮已点击算作验证完成。发现新形式先补清单，缺数据或缺部署时记录阻碍，版本变更后重新验证有关样本。

经验提炼、任务证据归属及 Git 更新规则见 [持续维护规范](maintenance.md)。
