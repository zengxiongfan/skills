# 表结构字典缓存

放常用表的字段字典，供正式文档 6.1 生成全量字段表。

- 文件名：`<TABLE>.json`（表名保留原始大小写）。
- 生成：`python scripts/build_table_dict.py --ddl <DDL文件或目录> --out assets/table-dict --markdown`
- 结构：`{ "table": "...", "fields": [{ "name", "type", "length", "raw_type", "nullable", "comment", "pk" }] }`
- 使用：写 `formal-content.md` 的 6.1 时优先读这里；没有缓存再用附录 A 的 DDL；都没有时只列变更字段并标“完整表结构待补”。
