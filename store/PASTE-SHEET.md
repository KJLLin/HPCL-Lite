# 提交时照着抄

Partner Center（`KJLLin.HPCL`，提交 1）逐页对照。**左边是页面位置，右边是可以整段复制的内容。**
全程约 10 分钟。需要家长登录，最后一步由家长点。

---

## ① 包（Packages）

先传这两个，传完确认都显示绿勾「已接受」：

```
dist/1.0.0-unsigned/x64/HPCL-1.0.0.0-x64.msix
dist/1.0.0-unsigned/arm64/HPCL-1.0.0.0-arm64.msix
```

传完核对卡片四行：标识名 `KJLLin.HPCL`、发布者 `CN=A6C847FE-BB33-4771-ABA7-5579EFDED0D0`、
版本 `1.0.0.0`、体系结构 `x64` / `ARM64`。

---

## ② 定价和可用性（Pricing and availability）

| 位置 | 选什么 |
|---|---|
| 市场 | 全球所有市场（默认，不动） |
| 可见性 / 受众 | 开放受众 |
| 可发现性 | 使此产品可用并在 Microsoft Store 中可发现 |
| 计划 · 发布 | 尽快在 |
| 计划 · 停止购置 | 永不在 |
| **基本价格** | **免费（Free）** ← 必须选，空着提交会报错 |
| 免费试用 | 无 |
| 销售定价 | 不新建 |
| 组织许可 · 联机 | 勾 |
| 组织许可 · 脱机 | 勾 |

> ⚠️ 注意：**这是「提交 1」的定价设置**，别在「产品概览」里改到别的地方去。

---

## ③ 属性（Properties）

| 位置 | 填什么 |
|---|---|
| **类别** | **实用工具（Utilities & tools）** |
| 子类别 | 留空 |
| 次要类别 | 留空 |
| 系统要求 · 最低 OS | Windows 10 版本 1809（10.0.17763.0），包内已声明 |
| 系统要求 · 内存 | 4 GB |
| 是否包含用户生成内容 | 是 |
| 无障碍 | 不勾（没有专门适配） |

改完点页面底部「保存」。

---

## ④ 年龄分级（Age ratings）

点「开始问卷」，地区选 **中国** 和 **美国**，按下表答：

| 问题 | 答案 |
|---|---|
| 暴力、血腥、性、裸体、粗俗语言、毒品、赌博、恐怖 | 全选 **否** |
| 用户间在线互动（聊天、多人服务器） | **是** |
| 允许用户分享个人信息 | **否** |
| 用户生成内容（UGC） | **是**（可安装第三方模组） |
| 内购 / 广告 | **否** |

预计给 **12+** 或 **13+**，直接接受。

---

## ⑤ 商店列表 · 中文（简体）

| 字段 | 内容 |
|---|---|
| 产品名称 | `HPCL` |
| 简短描述 | 见下 |
| 完整描述 | 见下 |
| 产品功能 | 见下（10 条，逐条粘） |
| 关键词 | `launcher, mod manager, modpack, java edition, game launcher, forge, fabric` |
| 隐私政策 URL | `https://github.com/KJLLin/HPCL-Lite/blob/main/store/PRIVACY.md` |
| 支持联系人 | `https://github.com/KJLLin/HPCL-Launcher/issues` |
| 网站 | `https://github.com/KJLLin/HPCL-Launcher` |
| 版权与商标 | `Copyright (C) 2026 KJLLin and contributors. Minecraft is a trademark of Mojang Studios. HPCL is not an official Minecraft product.` |
| 附加许可条款 | `GNU General Public License v3.0 — https://www.gnu.org/licenses/gpl-3.0.html` |
| 开发者 | `KJLLin` |

**简短描述**

```
HPCL 是一个轻量的 Minecraft: Java Edition 启动器：微软账号正版登录、多实例管理、模组与整合包安装、一键启动。非官方社区项目，与 Mojang Studios 及 Microsoft 无关联。
```

**完整描述**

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

**产品功能（逐条粘贴，10 条）**

```
微软账号正版登录，授权在微软官方页面完成
多实例管理，不同版本与模组互不干扰
支持 Forge、NeoForge、Fabric、Quilt 加载器
从 Modrinth 搜索安装模组
整合包一键导入与导出
自动识别本机 Java 运行时
深色与浅色主题
简体中文与英文界面
不收集遥测数据
开源，GPL v3.0
```

**截图（5 张，按顺序）**

```
store-shots/01-home.png        首页与实例列表
store-shots/02-account.png     添加微软账户
store-shots/03-download.png    版本与加载器列表
store-shots/04-mods.png        模组搜索（Modrinth）
store-shots/05-settings.png    设置页
```

**商店图标（300×300，单独上传）**

```
store/HPCL-StoreIcon-300.png
```

---

## ⑥ 商店列表 · 英语（美国）

| 字段 | 内容 |
|---|---|
| Product name | `HPCL` |
| Short description | 见下 |
| Description | 见下 |
| Keywords | `launcher, mod manager, modpack, java edition, game launcher, forge, fabric` |
| Privacy policy URL | `https://github.com/KJLLin/HPCL-Lite/blob/main/store/PRIVACY.md` |
| Support contact | `https://github.com/KJLLin/HPCL-Launcher/issues` |
| Website | `https://github.com/KJLLin/HPCL-Launcher` |
| Copyright | `Copyright (C) 2026 KJLLin and contributors. Minecraft is a trademark of Mojang Studios. HPCL is not an official Minecraft product.` |
| License terms | `GNU General Public License v3.0 — https://www.gnu.org/licenses/gpl-3.0.html` |

**Short description**

```
HPCL is a lightweight launcher for Minecraft: Java Edition with Microsoft sign-in, multi-instance management, mod and modpack installation. An unofficial community project, not affiliated with Mojang Studios or Microsoft.
```

**Description**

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

**Product features（same 10, English）**

```
Microsoft account sign-in through Microsoft's own pages
Multiple instances with independent mod sets
Forge, NeoForge, Fabric and Quilt support
Mod search and install from Modrinth
One-click modpack import and export
Detects the Java runtimes already installed
Dark and light themes
Simplified Chinese and English UI
No telemetry
Open source, GPL v3.0
```

---

## ⑦ 提交选项（Submission options）

**认证备注（Notes for certification）** — 1984 字符，在 2000 上限内，整段粘：

```
Third-party launcher for Minecraft: Java Edition. Contains and downloads no game
files, assets or accounts beyond what the user signs in with on Microsoft's page.
It manages instances, installs loaders/mods, and starts the owned game. Not a
game or a store.

TESTING WITHOUT A GAME ACCOUNT: first launch opens the main page. Browsing
instances, downloads, settings needs no sign-in. Microsoft is the only account
type (offline profiles removed on purpose); consent is hosted by
login.microsoftonline.com; our code never sees a password. Launching the game needs
an owning account, so no credentials are needed to verify UI or compliance.

PERMISSIONS: runFullTrust (normal for packaged Win32 apps) and
unvirtualizedResources - the latter keeps config, accounts and .minecraft saves in
the real %APPDATA%/%LOCALAPPDATA% folders, not the container, so uninstalling
does not delete saves. Writes limited to %LOCALAPPDATA%\HPCL, %APPDATA%\.hpcl and
the game folder. No camera/mic/location/broadFileSystem.

JAVA, ONLY AFTER CONSENT: a trimmed jlink runtime ships for the UI only; the game's
JDK is never redistributed. Installed JDKs are scanned first, including the official
launcher's runtimes. If none fits, a dialog names the required version and says the
~200 MB download is a runtime from Mojang's runtime catalogue, not game content. Nothing is fetched until Yes; declining offers Microsoft OpenJDK or
Eclipse Temurin.

DOWNLOADS: game files come from Mojang hosts, with BMCLAPI as the default mirror on
zh-CN systems (Mojang's CDN is slow there). Mojang stays the fallback; Settings lets
the user force either. Every file is checked against the SHA-1 in the official
manifest, so a mirror cannot substitute content. No self-update - the Store
delivers updates.

TRADEMARKS: HPCL contains no Mojang marks. Minecraft appears only to state
compatibility, with: NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED
WITH MOJANG. No Mojang/Microsoft logos or artwork. GPLv3.
```

**测试账号**：选「不需要」（不登录也能看完所有界面）

**监管通知 / 其他**：留空

---

## ⑧ 提交

点「提交以进行认证」，确认页核对：包 2 个、截图 5 张，然后由家长点确认。

**提交前最后一查**

- [ ] 类别是「实用工具」不是「游戏」
- [ ] 价格是「免费」
- [ ] 两个包都显示「已接受」，架构一个 x64 一个 ARM64
- [ ] 认证备注粘上了（1984 字符那段）
- [ ] 年龄分级问卷已提交并拿到评级

---

## 装机器上之前

商店版和自签名测试包 **Identity 相同、签名不同**，装之前先在「设置 → 应用」把 `HPCL` 测试包卸掉。
