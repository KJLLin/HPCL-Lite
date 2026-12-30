# 受限能力被拒后的复议（提交 2 起）

首次提交（`1152921505702838495`）2026-12-28 认证结果为 **Attention needed**，报告只有一条问题：

> **10.6.3 Capabilities** — Your request to use [unvirtualizedResources] has been reviewed and
> was denied based on the information provided. You may want to remove the restricted capability
> and resubmit. Alternatively, if you choose to request reconsideration with a new submission,
> please include new or expanded information in your business justification.
> · A valid support contact or a developer website URL.
> Submissions that do not provide new or expanded information will likely result in the same outcome.

`runFullTrust` 未受影响，其它内容/功能/商标/隐私检查均未列问题。

## 结论：走「复议重提」，不删能力

删掉 `unvirtualizedResources` 的后果（有代码和微软文档两重依据）：

- MSIX 文件系统虚拟化会把 App 新写入的 `%APPDATA%` 文件重定向到
  `%LOCALAPPDATA%\Packages\KJLLin.HPCL_anb6ktd0q0qcj\LocalCache\...`，对其他进程不可见、卸载即删。
- HPCL 的 `.minecraft`（`Metadata.MINECRAFT_DIRECTORY` = `%APPDATA%\.minecraft`）是**和官方启动器共用**的：
  不申请的话，HPCL 下载/新建的存档官方启动器看不到，游戏里写出的存档随卸载被删，用户已有的 .minecraft 也用不上。
- 微软文档给这个能力举的原始例子就是这个场景（games write save data to AppData, and that data needs to
  persist even after the game is uninstalled）。

所以先按原包复议（不改 manifest、不重打包），在理由里补上报告点名要的
「支持联系方式 + 开发者网站 URL」并扩大说明；若再次被拒，再考虑改成不依赖该能力的降级版本
（默认游戏目录改到包内、改商店描述、删「与官方启动器共用」功能点）。

## 重提前必做：把 Support info 填上

报告点名缺的就是这个。**属性（Properties）→ 支持信息（可选）**：

| 字段 | 值 |
|---|---|
| 网站 | `https://github.com/KJLLin/HPCL-Launcher` |
| 支持部门联系信息 | `https://github.com/KJLLin/HPCL-Lite/issues` |

（之前属性页 PDF 里这两栏是空的。先确认是否仍为空，空了就补。）

## 步骤

1. 打开「提交 2」：概述页 → 点 **重新提交**（会生成新提交并继承上次全部内容，无需重传包）。
2. 属性页 → 核对/补填上面两栏 Support info。
3. 提交 2 → **提交选项** → 「受限能力」框：
   - `runFullTrust` 理由**不动**（那次没被拒）。
   - `unvirtualizedResources` 理由**整段替换**为下面英文。
4. 其它页不动 → 提交以进行认证。

## 复议版英文理由（粘贴到 unvirtualizedResources 框）

```text
HPCL is a desktop game launcher for Minecraft: Java Edition. It manages instances, installs loaders and mods, and starts the game the user already owns. It is not a game or a store.

WHY THE REAL APPDATA FOLDER IS REQUIRED
The game, the official Minecraft Launcher and third-party tools all use %APPDATA%\.minecraft for worlds, mods, resource packs and settings. HPCL's main feature is sharing that folder with the official launcher, so existing worlds keep working and everything the game saves while started from HPCL lands where players expect it.

Without this capability, MSIX file-system virtualization redirects every new file HPCL writes under %APPDATA% into %LOCALAPPDATA%\Packages\KJLLin.HPCL_anb6ktd0q0qcj\LocalCache. That copy is private to HPCL and is deleted when HPCL is uninstalled. The consequences: a world created or downloaded through HPCL is invisible to the game and the official launcher; saves written during play are removed on uninstall; and the .minecraft folder the user already has cannot be reopened. This is exactly the case Microsoft documents for this capability: "games write save data to AppData, and that data needs to persist even after the game is uninstalled."

HOW IT IS USED (NARROW SCOPE)
On Windows 11 the manifest excludes only three folders from virtualization, not all of AppData:
- %APPDATA%\.minecraft: the game folder shared with the game and the official launcher
- %APPDATA%\.hpcl: launcher accounts and settings
- %LOCALAPPDATA%\HPCL: logs, caches and the Java runtime downloaded on demand
The legacy desktop6 flags are present only because Windows 10 lacks the per-folder syntax. runFullTrust is the only other capability requested. No broadFileSystemAccess, camera, microphone or location.

VERIFIABLE LINKS
Manifest: https://github.com/KJLLin/HPCL-Lite/blob/main/store/AppxManifest.xml
Developer website: https://github.com/KJLLin/HPCL-Lite
Support contact: https://github.com/KJLLin/HPCL-Lite/issues
```

## 500 字符上限（2026-12-29 实测）

提交选项的受限能力理由框**只能粘贴 500 字符**（上面长版在 `saves whil` 处被截断，正好第 500 字）。
贴下面这段 470 字符的短版：

```text
HPCL is a Minecraft: Java Edition launcher that shares %APPDATA%\.minecraft with the official launcher. Without unvirtualizedResources, MSIX redirects HPCL's new writes into LocalCache: worlds created via HPCL become invisible to the game and the official launcher, and saves are deleted on uninstall. Scope: only %APPDATA%\.minecraft, %APPDATA%\.hpcl, %LOCALAPPDATA%\HPCL.
Website: https://github.com/KJLLin/HPCL-Lite
Support: https://github.com/KJLLin/HPCL-Lite/issues
```

要点取舍：保留「共用 .minecraft」「不申请会被重定向进容器 → 游戏看不见、卸载删存档」「只豁免三个目录」「网站 + 支持链接」；删去背景介绍和微软原文引用。

## 核对过的事实

- `store/AppxManifest.xml` L48–56：`desktop6:RegistryWriteVirtualization=disabled`、
  `desktop6:FileSystemWriteVirtualization=disabled`，`virtualization:ExcludedDirectories` 三项为
  `$(KnownFolder:LocalAppData)\HPCL`、`$(KnownFolder:RoamingAppData)\.hpcl`、
  `$(KnownFolder:RoamingAppData)\.minecraft`。
- `store/AppxManifest.xml` L98–105：Capabilities 只有 `rescap:runFullTrust` + `rescap:unvirtualizedResources`。
- `HMCL/src/main/java/org/jackhuang/hmcl/Metadata.java` L95–97、L112–121、L156–159：
  STORE_MODE 下 `HMCL_LOCAL_HOME = %LOCALAPPDATA%\HPCL`，`MINECRAFT_DIRECTORY = %APPDATA%\.minecraft`，
  `HMCL_USER_HOME = %APPDATA%\.hpcl`。
- PFN `KJLLin.HPCL_anb6ktd0q0qcj` 与 `store/PRODUCT-IDENTITY.md` 一致。
- 三个链接均公开可访问（HTTP 200）。
---

## 第二轮（12-29）认证结果：复议被拒，且新增 10.1.21 类别问题

用户按上面 470 字版本 + 支持信息重提后，2026-12-29 报告（`reports/cert2/1230.pdf`）状态仍是
**Attention needed**，列了两条：

1. **10.1.21 Inaccurate Representation** — "The game is assigned to an app category but has game
   functionality. Please create a new game in a game category. For more information regarding
   categories, see: https://docs.microsoft.com/en-us/windows/uwp/publish/category-and-subcategory-table."
2. **10.6.3 Capabilities** — `unvirtualizedResources` 又一次以完全相同措辞被拒
   （"based on the information provided … A valid support contact or a developer website URL"）。

判断：复议路线走死，不再往理由框里加字。下一步方向：

- **能力**：删 `unvirtualizedResources`（连带 `desktop6:*Virtualization` 两行和 `virtualization:ExcludedDirectories` 块），
  商店版默认游戏目录挪出 AppData、文案去掉「与官方启动器共用 .minecraft / 卸载不删存档」的承诺，
  认证备注权限段只留 `runFullTrust`，重新打包提交。
- **类别**：按 10.1 政策「游戏产品必须在 Store 里归为游戏」。未发布过的产品可在新提交的属性页里试选「游戏」
  （微软文档：*Once you publish this product, you won't be able to pick the Games category in a new
  submission.*）；下拉没有「游戏」就只能照报告说的新建一个「游戏」产品（新 Identity → 重打包 → 全量重填）。
  官方 Minecraft Launcher 在 Store 里就是「游戏 → 动作与冒险」。转成游戏后，市场页的中国区要 ISBN
  （版号），没有就只能不勾中国区——国内商店搜不到。
