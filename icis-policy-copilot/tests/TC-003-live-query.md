# TC-003 实时查询 LiveCatalog

## 目标

验证 0.3.0 的实时查询：

- `config/queries.json` 9 条参数化 SQL；
- 每次 `spec`/`create` 查 UAT 当前产品，不依赖 `catalog.db` 快照；
- 实时失败才回退快照，并带 `_source`/`_live_error`；
- 直接 `create` 到 `AppFlag=1`。

## 结果

| 项目 | 结果 |
|---|---|
| `products --category 年金` | 实时查询，约 2.9s |
| `spec PPLQ023/13W` | `_source=live`，约 3.6s |
| `spec PPLQ025` | `_source=live`，默认领取 5/5/12，InsuYear 10，PayEndYear 3 |
| `create PPLQ023/13W` 投保人≠被保人 | `P00025098036`，AppFlag=1，保费 10,000，保额 9,179.8，总耗时 12.3s |
| `create PPLQ025` | `P00025098035`，AppFlag=1，保费 10,000，保额 27,896.8 |
| `create PNSR049/AMR1` | `P00025098037`，AppFlag=1，保费 1,102.9 |
| `create PPLQ023/13W` 输出增强 | `P00025098038`，AppFlag=1；姓名/关系 01/生效 2026-11-07；spec 3275ms，create 9496ms，总 12800ms |

## 说明

- 单次 `spec` 9 条 SQL，约 3.6s；可接受。
- 如果 Oracle 不可用/超时，`live_catalog.build_spec` 回退 `catalog.db`，`_source=snapshot`，不阻塞造单。
- 过期产品 PMLQ017/PNLQ003 的“历史生效日保费变化”边界仍存在，不属于实时查询问题。
