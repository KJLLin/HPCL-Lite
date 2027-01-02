# 提交时照着抄（新「游戏」产品 · 提交 1）

> 这份表对应**新建的「游戏」产品**。旧的 `9NRB4TDL2VFK`（应用类，被 10.1.21 + 10.6.3 拒了两次）不再用，也别再点它。
> 页面顺序：包 → 定价和可用性 → 属性 → 年龄分级 → 商店列表 → 提交选项。
> 全程约 15 分钟，最后一步的「提交」由家长账号点。

---

## 0. 新建「游戏」产品（还没建才做）

1. Partner Center → **应用和游戏** → 右上 **新建产品** → 选 **「游戏」**（不是「应用」）。
2. 保留名称，按顺序试：
   `HPCL Launcher` → `HPCL 启动器` → `HPCL` → `KJLLin HPCL` → `HPCL Craft Launcher`
   （前三个是旧应用产品预留过的名字，同账号能不能给新产品用要试了才知道；提示被占用就换下一个。）
3. 建好后打开 **产品标识（Product identity）**，抄下：

| 项 | 值 |
|---|---|
| Package/Identity/Name | 新建产品页面显示的，形如 `KJLLin.XXXXXX`（**不是**旧的 `KJLLin.HPCL`） |
| Package/Identity/Publisher | `CN=A6C847FE-BB33-4771-ABA7-5579EFDED0D0`（以页面为准） |
| PublisherDisplayName | `KJLLin` |

4. 把这个 Identity Name 发给助手；或自己去 GitHub `KJLLin/HPCL-Lite` → Settings → Secrets and variables → Actions → Variables，
   把 `STORE_IDENTITY_NAME` 改成它，`STORE_PUBLISHER` 若变了也改。
5. 出包：GitHub → Actions → **Build Microsoft Store package (MSIX)** → Run workflow → `sign` 不勾、`version` 留空 → Run。
   跑完下载这次 run 的 2 个 artifact：`HPCL-1.0.0.<run>-x64.msix`、`HPCL-1.0.0.<run>-arm64.msix`。
6. **设备家族可用性**：只勾 **Windows 10/11 桌面**，**不勾 Xbox**（勾了会要 Xbox Live 创意者计划）。

---

## ① 包（Packages）

依次上传 2 个**未签名**提交包（x64 一个、ARM64 一个）。传完后每张包卡要看到 4 行都对、且是绿勾「已接受」：

| 卡上的行 | 应该是 |
|---|---|
| 包标识名称 | 新产品的 Identity Name（如 `KJLLin.XXXXXX`） |
| 发布者 | `CN=A6C847FE-BB33-4771-ABA7-5579EFDED0D0` |
| 版本 | `1.0.0.<run>`（4 段） |
| 体系结构 | `x64` / `ARM64` |

报错对照：

| 报错 | 原因 | 处理 |
|---|---|---|
| `Package identity doesn't match the reserved identity` | 传了旧 identity 的包（`KJLLin.HPCL` 那版） | 换新跑出来的包 |
| `The package publisher does not match` | 传了自签名测试包 | 用 workflow 输出的未签名包 |
| `Package version is lower than the last published version` | 版本回退 | 首次不会遇到；以后只加第 4 段 |

---

## ② 定价和可用性（Pricing and availability）

| 位置 | 选什么 |
|---|---|
| **市场** | **取消勾选「中国」**——游戏类目里中国标着「中国（需要 ISBN）」，没版号；其余市场全勾 |
| 可见性 / 受众 | 开放受众 |
| 可发现性 | 使此产品可用并在 Microsoft Store 中可发现 |
| 计划 · 发布 | 尽快在 |
| 计划 · 停止购置 | 永不在 |
| **基本价格** | **免费（Free）** ← 必须选，否则顶部红字消不掉 |
| 免费试用 | 无 |
| 销售定价 | 不新建 |
| 组织许可 · 联机 | 勾 |
| 组织许可 · 脱机 | 勾 |

> 红字「没有为可购买的产品创建 PriceSchedule / 必须为此产品配置价格」消失才算配好。

---

## ③ 属性（Properties）

| 位置 | 填什么 |
|---|---|
| **类别** | **游戏（Games）**（新产品建的时候就是游戏，页面应固定） |
| **流派 / 子类别** | **其他（Other）**（最多可选 3 个，选 1 个就够） |
| 次要类别 | 游戏没有次要类别，不用管 |
| **隐私策略 URL** | `https://github.com/KJLLin/HPCL-Lite/blob/main/store/PRIVACY.md` |
| **网站**（支持信息） | `https://github.com/KJLLin/HPCL-Launcher` |
| **支持部门联系信息**（支持信息） | `https://github.com/KJLLin/HPCL-Lite/issues` |
| 系统要求 · 最低 OS | Windows 10 版本 1809（10.0.17763.0），包里已声明 |
| 系统要求 · 内存 | 4 GB |
| 是否包含用户生成内容 | 是（模组） |
| 边界设置 | 第一项 **坐姿 + 站姿** |
| 无障碍 | 不勾 |
| 辅助类别 | 留空 |
| 产品声明（八项） | **全不勾** |

改完点页面底部「保存」。隐私策略那条红字消失才对。

---

## ④ 年龄分级（Age ratings）

点「开始问卷」，国家/地区选 **中国** 和 **美国**，按下表答：

| 问题 | 答案 |
|---|---|
| 暴力、血腥、性、裸体、粗俗语言、毒品、赌博、恐怖 | 全选 **否** |
| 用户间在线互动（聊天、多人服务器） | **是** |
| 允许用户分享个人信息 | **否** |
| 用户生成内容（UGC） | **是**（可装第三方模组） |
| 内购 / 广告 | **否** |

答完按系统给的分级直接接受（上次是 IARC 3+ / ESRB E / PEGI 3）。

---

## ⑤ 商店列表 · 中文（简体）

| 字段 | 内容 |
|---|---|
| 产品名称 | `HPCL 启动器`（若保留名不同，写保留的那个） |
| 简短描述 | 见下 |
| 完整描述 | 见下 |
| 产品功能 | 见下（10 条，逐条粘） |
| 关键词 | `启动器, 模组管理, 整合包, 光影, 资源包, 存档管理, 沙盒游戏` |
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
• 游戏文件夹：默认使用 %USERPROFILE%\HPCL\minecraft，存档、资源包、截图、服务器列表都在这里，
  卸载启动器不会删掉；需要独立模组环境的实例可以在创建时开启隔离
• 实例导出与导入：把整合包打包分享，或导入他人分享的实例
• 深色/浅色主题与中文界面

数据与隐私
• 不收集遥测，不上传存档、日志或服务器地址
• 设置与日志保存在应用自己的数据文件夹
• 商店版由 Microsoft Store 负责更新，应用不会自行下载安装包替换自身

关于本应用
HPCL 是开源社区项目，源代码以 GNU GPL v3.0 发布：https://github.com/KJLLin/HPCL-Launcher
本应用不包含、也不分发 Minecraft 游戏本体或任何游戏资源；你需要自行拥有合法的游戏授权。
本应用与 Mojang Studios、Microsoft 无隶属、赞助或背书关系。
NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG.
```

**产品功能（逐条粘，10 条）**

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

**截图（5 张，按顺序上传，说明文字可选填）**

```
01-home.png      首页与实例列表
02-account.png   微软账号登录入口
03-download.png  下载页：版本与加载器列表
04-mods.png      模组搜索（Modrinth）
05-settings.png  设置页
```

**商店图标（300×300，单独上传）**：`HPCL-StoreIcon-300.png`

**可选素材**（不上传也不扣分；想传就传）：`HPCL-StoreArt-1080.png`（1:1）与 `HPCL-StoreHero-1920.png`（16:9）。

---

## ⑥ 商店列表 · 英语（美国）

先到「管理 Store 一览语言」里确保有 **英语（美国）**，再填：

| 字段 | 内容 |
|---|---|
| Product name | `HPCL Launcher`（若保留名不同，写保留的那个） |
| Short description | 见下 |
| Description | 见下 |
| Keywords | `launcher, mod manager, modpack, java edition, game launcher, forge, fabric` |
| Privacy policy URL | `https://github.com/KJLLin/HPCL-Lite/blob/main/store/PRIVACY.md` |
| Support contact | `https://github.com/KJLLin/HPCL-Launcher/issues` |
| Website | `https://github.com/KJLLin/HPCL-Launcher` |
| Copyright | `Copyright (C) 2026 KJLLin and contributors. Minecraft is a trademark of Mojang Studios. HPCL is not an official Minecraft product.` |
| License terms | `GNU General Public License v3.0 — https://www.gnu.org/licenses/gpl-3.0.html` |
| Developer | `KJLLin` |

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
• Game folder: worlds, resource packs, screenshots and server lists live in %USERPROFILE%\HPCL\minecraft and
  are kept when the launcher is uninstalled; isolated instances can be created when a mod set needs its own folder
• Instance export and import: share a modpack as one file, or import someone else's
• Dark and light themes, full Chinese and English interface

Data and privacy
• No telemetry; saves, logs and server addresses are never uploaded
• Settings and logs live in the app's own data folder
• Store builds are updated by Microsoft Store; the app never downloads and replaces itself

About
HPCL is an open-source community project licensed under GNU GPL v3.0: https://github.com/KJLLin/HPCL-Launcher
This app does not include or redistribute the Minecraft game or any game assets. You need your own legitimate license.
This app is not affiliated with, sponsored or endorsed by Mojang Studios or Microsoft.
NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG.
```

**Product features（10 条）**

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

截图同中文那份（5 张共用一套），说明文字可留空或写英文名。

---

## ⑦ 提交选项（Submission options）＋ 补充信息

**发布暂缓选项**：选第一项「在此提交通过认证后立即予以发布」。

**「为何需要使用 runFullTrust 功能，如何在产品中使用？」** 框里粘（497 字符，500 上限内）：

```
HPCL is a JavaFX desktop app packaged as a Win32 MSIX. runFullTrust is required to:
1. Start the game: spawn javaw.exe with classpath and JVM arguments as a child process.
2. Read and write the game folder %USERPROFILE%\HPCL\minecraft (worlds, mods, resource packs) and let the game do the same.
3. Download game files (version JSON, libraries, assets, mods) into folders the user picks.
4. Run the trimmed JRE inside the package that draws the UI.
No admin rights, no system changes; not a store.
```

> 这一版包里 `unvirtualizedResources` 已删掉，所以**不会再有第二个红框**。如果还看到它，说明传错包了（传了旧包）。

**补充信息 → 其他测试信息（页面底部，认证说明 / Notes for certification）**：粘 `03-认证备注-其他测试信息.txt` 的 1999 字符全文，不要改换行。

**测试账号**：选「不需要」。
**监管通知 / 备注**：留空。

---

## ⑧ 提交前最后核对

- [ ] 包：两个都「已接受」，标识名是**新 Identity**（不是 `KJLLin.HPCL`），版本 1.0.0.<run>，x64 + ARM64
- [ ] 市场：**没勾中国**；其余市场已勾
- [ ] 基本价格：免费（红字消失）
- [ ] 类别：**游戏**；流派 **其他**；次要类别空
- [ ] 隐私策略 URL 已填（红字消失）
- [ ] 属性 → 支持信息：**网站** + **支持部门联系信息** 都填了
- [ ] 年龄分级：问卷已交、分级已接受
- [ ] 中文一览：名称 / 简短 / 完整 / 10 条功能 / 5 张截图 / 关键词 都填了
- [ ] 英文一览：名称 / 简短 / 完整 / 10 条功能 / 关键词 / 版权 / 许可 / 开发者 都填了
- [ ] 300×300 图标已传
- [ ] 提交选项：runFullTrust 理由已粘（497 字符）
- [ ] 其他测试信息：认证备注已粘（1999 字符）
- [ ] 发布暂缓选项：第一项

全勾完 → **提交以进行认证** → 确认页核对（包 2 个、截图 5 张）→ 由家长点确认。
提交后状态：已提交 → 认证中 → 发布中 → 已发布（通常 1–3 个工作日）。

---

## 装机器上之前

商店版和自签名测试包的 Identity 不一样了（新的 Identity 不是 `KJLLin.HPCL`），装商店版不用卸载旧测试包，但旧测试包可以顺手卸掉。
