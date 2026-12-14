# 依赖收尾失败（pm）的机制与恢复

## 更新流程的实际构成
1. git pull（到 `origin/main`）
2. `hermes updater` 尾部 = 调 `hermes_cli/source_completion.py --finish-update`（product / launcher / maintenance）
3. follow-up `dependencies`：跑 `hermes pm install`（工具链 + venv）

失败形态：1、2 成功，3 失败 → `hermes update` 仍 exit 0，只在 `update.log` 写
`⚠ Update follow-up 'dependencies' did not finish: python: install failed: download failed from <url>: <urlopen error timed out> … — retry, or run `hermes pm doctor` (dependencies not installed yet — the next launch retries)`
收据 `latest.json` 可能仍显示 success。

## 怎么确认「更新到底完成了没」
- `tail -30 ~/.hermes/logs/update.log` 找上面的 ⚠ 行
- `hermes gateway status` 的三种 ⚠：
  - `A previous hermes update pulled new code but did not restart running gateways`
  - `install out of sync (node: not installed or outdated; npm: …; pnpm: …; venv: out of sync with uv.lock)`
  - `Installed gateway service definition is outdated`
- `hermes cron list` 首行：`a source update is unfinished; run hermes update from a shell to finish it`
- 网关进程是否换过：`systemctl --user show -p MainPID -p ActiveEnterTimestamp hermes-gateway.service`（服务名 `hermes-gateway.service`，user unit）
- 更新锁：`<repo>/.git/hermes-update.lock`（内容含持有者 pid 行）。有锁时 `hermes cron list`/`gateway status` 会先打 unfinished 提示，别并行跑第二个 update。

## 收尾进程（cron.scheduler 拉起）
`python3 -m cron.scheduler` 会启动：
- `…/python3 -I -B -u …/hermes_cli/source_completion.py --source <repo> --finish-update`
- 真正干活的是新 venv 的 python（`~/.hermes/installs/<id>/environments/<id>/venv/bin/python -I -B -u … --finish-update --prepared`）
- 它内部会 `git fetch --depth 1 origin <sha>` 和 `git fetch origin 'refs/tags/v*'`，几分钟；网络抖动时可能停在那
- 它结束后 unfinished 提示消失（不需要手工干预）

## 运行链（谁在跑 hermes）
`~/.local/bin/hermes` → `~/.hermes/hermes-agent/.hermes/bin/hermes`（sh 包装）→ exec `~/.hermes/tools/python-3.14.x-…/bin/python3 -I -c …` bootstrap → 激活 `~/.hermes/installs/<id>/environments/<id>/venv`。
仓库根下的 `venv/`（3.11）是旧安装方式遗留，不参与运行——别拿它当依据。

## pm store 布局（这就是能手动塞包的原因）
- store root：`~/.hermes/tools`（`pm/paths.py` → `writable_store_root()`）；`facts.json` 记录已装包（entry / version / artifacts / digest）
- fetch 缓存：`~/.hermes/tools/fetch-<sha256>/<单个文件>`；`pm/store.py::Store.fetch_many()` 若该目录存在且 `len(files) == 1 and files[0].is_file()` 就直接把它当 destination，不再下载
- 否则走 `pm/downloader.py::Download`：多连接 + Range + 断点续传；部分文件在 `~/.hermes/cache/partials/<sha256(url)>.part`（预分配稀疏文件，`ls` 看是完整大小但 `du` 很小）与同名 `.ranges` JSON：`{"total": …, "etag": …, "sha256": …, "ranges": [[start,end],…]}`；`ranges: []` = 零进展
- 锁：`pm/lock.json` → `packages.<name>.artifacts["<target>"] = {sha256, url}`，`packages.<name>.version`；target 形如 `linux-x64`
- 镜像：`pm/artifact-mirror.json` origin `https://hermes-assets.nousresearch.com` + prefix `upstream/sha256/`，`pinned_source()` 把它作为 fallback 源；npm 镜像可由 env 改（`npm_registry_url()`）

## pm doctor 输岀符号
- `✓ <tool> <version>` —— 已装
- `? <tool>: not installed` / `? <tool>: outdated` —— 没装/过期
- `- <tool>: n/a on linux-x64` —— 本平台不适用
- `⚠ optional <tool> was not installed; its tools stay unavailable until hermes pm install <tool> succeeds` —— 可选项，不阻塞

## 恢复步骤（顺序）
1. `hermes pm install` 重试（后台；模板 `scripts/pm_install_retry.sh`，每轮查 `df`，<1GiB 就中止）
2. 下载超时/重置 → 从 `pm/lock.json` 取 url+sha256 → curl 下到 `fetch-<sha256>/` → `sha256sum` 对得上 → 再跑 `pm install`
3. `hermes pm doctor` 无 venv 失配后，才用 `systemd-run --user --unit=hermes-gw-restart --on-active=45s --collect ~/.local/bin/hermes gateway restart` 延时重启
4. 重启后核对版本、gateway PID/时间、⚠ 清零、cron job 恢复

## 实测特征（本机网络）
- pm 的 python 下载器：`timed out` 与 `[Errno 104] Connection reset by peer` 交替出现，6 轮重试 12 分钟零进展
- 同一 URL 用 `curl -sSL`：76MB / 4.5s；`curl -I` 也能看到 302 → 200，`content-length: 76270309`
- 结论：**“下载失败”先测 curl**，curl 行就用预下载塞缓存，不要继续干等 pm 的重试
