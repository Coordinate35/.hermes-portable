# 更新通道解析机制（代码地图）

安装目录：`/home/coordinate35/.hermes/hermes-agent`（git 安装）。

## 关键文件
| 文件 | 作用 |
|:---|:---|
| `hermes_cli/source_releases.py` | `_PUBLIC_BASE = "https://hermes-assets.nousresearch.com"`；`resolve_source_target()` 把 channel 解析成 git 分支 / 具体 commit |
| `hermes_cli/release_channels.py` | `ChannelReader`：拼 `releases/channels/<name>.json`、读、校验 JSON/摘要；异常类型 `ChannelNotFound` / `ChannelError` |
| `hermes_cli/update_cmd.py` | 捕获 OSError/ValueError/subprocess 错误，打印 `✗ Could not resolve the <channel> source channel: …` 后 `sys.exit(1)` |

## 读取失败的三种映射
- HTTP 404 → `ChannelNotFound`
- 其它 HTTP 状态 → `ChannelError("Channel read unavailable: HTTP <code>")`
- 网络层（OSError / URLError，连接重置、超时、TLS 失败）→ `ChannelError("Channel read unavailable")`

**报错里带不带 HTTP 码，能直接区分是服务器回了错，还是链路被打断**：`Channel read unavailable.`（无码）＝链路层失败；`Channel read unavailable: HTTP 5xx`＝服务端问题。

## 404 不是死路
`resolve_source_target()` 对 `main` 通道特判：遇到 `ChannelNotFound` 且 channel 就是 `main` 时，回退成"跟随 main 分支、用 git 拉"。也就是说 main 通道记录不存在是正常状态——**真正卡住更新的只有"读不到"（连接被重置），不是"记录不存在"**。所以修复方向永远是让这一次 GET 成功，而不是去找/改通道记录。

## 收据字段速查（`~/.hermes/logs/update_receipts/latest.json`）
- `outcome` / `exit_code` / `stop_reason`
- `pre_update.sha` vs `post_update.sha`：相同 = 未应用任何代码变更
- `stages[]`：成功到哪个阶段（如只有 `plan` = 卡在解析通道，连 fetch 都没开始）
- `skips[]`：如 `pre_update_backup` 被 `updates.pre_update_backup: false` 关闭
- `plan.runtimes[]`：网关 pid / supervisor（systemd）/ 当前 code_sha —— 判断重启方式
