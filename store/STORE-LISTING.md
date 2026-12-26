# Microsoft Store 上架文案（可直接粘贴）

Partner Center 的“商店列表”按语言分别填写。下面给出中文（zh-CN）与英文（en-US）两套，字段长度均符合 Partner Center 的限制。

> 命名红线只有三条：**产品名称、图标、关键词**不得让 “Minecraft” 成为主导元素或品牌标识。
> 依据是 Mojang Usage Guidelines 的 Naming Guidelines —— 允许在**描述**里二次使用名称，条件是「为诚实描述用途所必需」且「不是完整名称的主导或识别性部分」；同时禁止把名称用作关键词。
> 截图不在此列：应用界面里出现 “Minecraft” 字样（例如快捷入口“立即进入 Minecraft”、第三方模组的自述）属于描述性使用，不需要回避。

## 1. 产品名称（需先在 Partner Center 预留）

```
HPCL
```

若 `HPCL` 已被占用，按优先级使用：`HPCL Launcher` → `KJLLin HPCL` → `HPCL Craft Launcher`。**不要**用 `Minecraft Launcher`、`MC 启动器`。

## 2. 简短描述（≤270 字符）

中文：

```
HPCL 是一个轻量的 Minecraft: Java Edition 启动器：微软账号正版登录、多实例管理、模组与整合包安装、一键启动。非官方社区项目，与 Mojang Studios 及 Microsoft 无关联。
```

英文：

```
HPCL is a lightweight launcher for Minecraft: Java Edition with Microsoft sign-in, multi-instance management, mod and modpack installation. An unofficial community project, not affiliated with Mojang Studios or Microsoft.
```

## 3. 完整描述

中文：

```
HPCL 是一个独立的 Minecraft: Java Edition 启动器，帮助你在一台电脑上管理多个游戏实例、安装模组与整合包，并用微软账号正版登录后启动游戏。

主要功能
• 微软账号正版登录：授权在微软官方页面完成，HPCL 不接触你的密码
• 多实例管理：为不同版本、不同模组组合建立独立实例，互不干扰
• 版本与加载器安装：支持 Forge、NeoForge、Fabric、Quilt 等常见加载器
• 模组与整合包：从 Modrinth 搜索、安装、更新
• Java 运行时管理：自动识别已安装的 Java，或按版本要求选择运行时
• 与官方启动器互通：默认不隔离原版实例，直接使用 %APPDATA%\.minecraft，存档、资源包、截图、服务器列表与官方启动器
  共享同一份；需要独立模组环境的实例可以在创建时开启隔离
• 实例导出与导入：把整合包打包分享，或导入他人分享的实例
• 深色/浅色主题与中文界面

数据与隐私
• 不收集遥测，不上传存档、日志或服务器地址
• 设置与日志保存在 %LOCALAPPDATA%\HPCL
• 商店版由 Microsoft Store 负责更新，应用不会自行下载安装包替换自身

关于本应用
HPCL 是开源社区项目，源代码以 GNU GPL v3.0 发布：https://github.com/KJLLin/HPCL-Launcher
本应用不包含、也不分发 Minecraft 游戏本体或任何游戏资源；你需要自行拥有合法的游戏授权。
本应用与 Mojang Studios、Microsoft 无隶属、赞助或背书关系。
NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG.
```

英文：

```
HPCL is a standalone launcher for Minecraft: Java Edition. It keeps several game instances side by side, installs mods and modpacks, and signs you in with your Microsoft account before launching the game.

Highlights
• Microsoft sign-in: authorization happens on Microsoft's own pages; HPCL never sees your password
• Multiple instances: separate versions and mod sets without interference
• Version and loader install: Forge, NeoForge, Fabric, Quilt and more
• Mods and modpacks: search, install and update from Modrinth
• Java runtime management: reuse an installed JDK or pick the runtime a version needs
• Shares data with the official launcher: vanilla instances use %APPDATA%\.minecraft directly, so worlds, resource
  packs, screenshots and server lists are the same files the official launcher reads; isolated instances can be
  created when a mod set needs its own folder
• Instance export and import: share a modpack as one file, or import someone else's
• Dark and light themes, full Chinese and English interface

Data and privacy
• No telemetry; saves, logs and server addresses are never uploaded
• Settings and logs live in %LOCALAPPDATA%\HPCL
• Store builds are updated by Microsoft Store; the app never downloads and replaces itself

About
HPCL is an open-source community project licensed under GNU GPL v3.0: https://github.com/KJLLin/HPCL-Launcher
This app does not include or redistribute the Minecraft game or any game assets. You need your own legitimate license.
This app is not affiliated with, sponsored or endorsed by Mojang Studios or Microsoft.
NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG.
```

## 4. 产品功能（最多 20 条，每条 ≤200 字符）

1. `微软账号正版登录，授权在微软官方页面完成`
2. `多实例管理，不同版本与模组互不干扰`
3. `支持 Forge、NeoForge、Fabric、Quilt 加载器`
4. `从 Modrinth 搜索安装模组`
5. `整合包一键导入与导出`
6. `自动识别本机 Java 运行时`
7. `深色与浅色主题`
8. `简体中文与英文界面`
9. `不收集遥测数据`
10. `开源，GPL v3.0`

## 5. 关键词（最多 7 个，每个 ≤30 字符）

Keywords 是按语言分开的字段，中文那份填中文词即可，不要求和英文一一对应。微软只限制数量和长度，不限字符集。

英文（en-US）：

```
launcher, mod manager, modpack, java edition, game launcher, forge, fabric
```

中文（zh-CN）：

```
启动器, 模组管理, 整合包, 光影, 资源包, 存档管理, 沙盒游戏
```

⚠️ 不要放 `Minecraft`、`Mojang`、`MC`，也不要放 `我的世界`——那是 Minecraft 的官方中文名，同样属于他方商标。Mojang 指南明确禁止把他方名称用作搜索标签。

`我的世界` 是中国区搜索量最大的词，放弃它意味着少掉相当一部分自然流量；这是合规要求，不用变通写法去绕（写「我的世界启动器」这类变体同样算使用商标）。

## 6. 分类与受众

| 字段 | 建议值 |
| --- | --- |
| 类别 | **实用工具（Utilities & tools）**，无子类别，次要类别留空 |
| 受众 | 公众（Public） |
| 年龄分级 | 按 IARC 问卷如实填写；启动器本身不含暴力/成人内容，通常 3+ 或 7+ |
| 市场 | 全球；若担心 Minecraft 在部分地区的内容限制，可先只投放主要市场 |

> **为什么不选"游戏"**：Policy 10.1 强制归类的只有三种 —— 远程游玩/远程控制**运行在其他设备或平台上**的游戏、提供订阅服务游戏库访问的客户端、同一游戏的多版本或同系列合集。本应用是本地启动器：不串流、不控制其他设备、后端没有游戏库、不分发游戏本体，三条都不沾。商店里同类的 Minecraft 工具（如 Vanilla RTX App）就归在 `Utilities & tools`。归游戏还会把产品拖进 Xbox 商店体系，并让中国区多一道游戏类材料要求。

## 7. 其他字段

| 字段 | 内容 |
| --- | --- |
| 隐私政策 URL | `https://github.com/KJLLin/HPCL-Lite/blob/main/store/PRIVACY.md`（与 App 内“关于 → 隐私政策”入口一致；GitHub 公开页面，无需登录） |
| 支持联系人 | `https://github.com/KJLLin/HPCL-Launcher/issues` |
| 网站 | `https://github.com/KJLLin/HPCL-Launcher` |
| 版权与商标 | `Copyright (C) 2026 KJLLin and contributors. Minecraft is a trademark of Mojang Studios. HPCL is not an official Minecraft product.` |
| 附加许可条款 | `GNU General Public License v3.0 — https://www.gnu.org/licenses/gpl-3.0.html` |
| 开发者 | `KJLLin` |

## 8. 截图清单（建议 5 张，1920×1080 或更高）

1. 首页与实例列表
2. 微软账号登录入口（停在微软官方授权页之前，不要截到真实账号）
3. 下载页：版本与加载器列表
4. 模组搜索页（Modrinth）
5. 设置页（语言、主题）

截图要求：真实运行画面、不含 Minecraft 官方 logo、不出现他人账号信息、不出现破解/离线登录相关界面。

## 9. 提交前自检

- [ ] 产品名不含 Minecraft/Mojang
- [ ] 产品名、图标、关键词不以 Minecraft 为主导元素
- [ ] 图标与横幅不使用 Mojang/Microsoft 的 logo 或游戏美术素材（截图展示的是应用自身界面，不受此限）
- [ ] 描述含 “NOT AN OFFICIAL MINECRAFT PRODUCT” 声明
- [ ] 关键词不含商标
- [ ] 隐私政策 URL 可公开访问（未登录也能打开）
- [ ] 类别选为实用工具（Utilities & tools），子类别留空
- [ ] 包版本号四段且比上一次提交更高
- [ ] 开发中心“身份”页的 Identity/Publisher 与打包参数完全一致