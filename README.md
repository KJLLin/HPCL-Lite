<p align="center">
  <img src="config/launcher/hpcl-logo-96.png" width="80" height="80" alt="HPCL Lite">
</p>

<h1 align="center">HPCL 极速版</h1>

<p align="center">
  面向 Microsoft Store 的 HPCL 构建线 · 自带运行时 · 无自更新
</p>

<p align="center">
  <a href="https://github.com/KJLLin/HPCL-Launcher#readme">主仓库与完整文档</a> ·
  <a href="store/README.md">打包与上架流程</a> ·
  <a href="#下载">下载</a> ·
  <a href="https://github.com/KJLLin/HPCL-Launcher/issues">反馈问题</a>
</p>

本仓库是 [HPCL](https://github.com/KJLLin/HPCL-Launcher) 的**商店构建线**。启动器功能与主仓库一致，只是为 MSIX 分发做了必要的适配。

## 和主仓库的区别

| 项目 | 主仓库 | 本仓库 |
| --- | --- | --- |
| 运行环境 | 需要 Java 17+ | **自带裁剪运行时，免装 Java** |
| 工作目录 | 程序所在目录 `.hpcl` | `%LOCALAPPDATA%\HPCL`（MSIX 安装目录只读） |
| 更新方式 | GitHub Releases 热更新 | **由 Microsoft Store 更新**，应用不自行替换 |
| 分发格式 | JAR / EXE / DEB | `.msix`（x64） |
| 图标 | HPCL | HPCL + 右下角**闪电角标** |

除以上四点外，代码与主仓库同源。功能说明、账户规则、下载源、常见问题全部以 **[主仓库 README](https://github.com/KJLLin/HPCL-Launcher#readme)** 为准。

## 下载

- **Microsoft Store**：搜索 `HPCL`（[商店链接](https://apps.microsoft.com/detail/9NRB4TDL2VFK)，上架后可用）
- **其他平台**（Windows/macOS/Linux 的 JAR、EXE、DEB）：请到[主仓库发布页](https://github.com/KJLLin/HPCL-Launcher/releases)

## 构建

商店包由 [`.github/workflows/store-msix.yml`](.github/workflows/store-msix.yml) 在 `windows-latest` 上自动生成，手动触发即可，产物在 Actions 的 Artifacts 里。

本地构建、Partner Center 参数、商店文案与审核说明见 **[`store/README.md`](store/README.md)**。

## 同步上游

本仓库历史独立重建，与主仓库没有共同祖先，合并时需显式允许无关历史：

```bash
git fetch https://github.com/KJLLin/HPCL-Launcher.git main
git merge --allow-unrelated-histories FETCH_HEAD
```

## 许可与声明

本项目基于 [HMCL](https://github.com/HMCL-dev/HMCL)，按 **GNU GPL v3.0** 分发，许可证全文见 [LICENSE](LICENSE)。

HPCL 是非官方社区项目，与 Mojang Studios、Microsoft 无隶属或背书关系，不包含也不分发 Minecraft 游戏本体或任何游戏资源。

> NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG.

开发：[KJLLin](https://github.com/KJLLin) 与 [QinYibo2013](https://github.com/QinYibo2013)