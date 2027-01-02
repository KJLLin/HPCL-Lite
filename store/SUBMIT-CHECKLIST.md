# HPCL-Lite 微软商店提交清单（新「游戏」产品版）

> 旧的 `KJLLin.HPCL` / `9NRB4TDL2VFK`（应用类）两次被拒，已停用：
> - 12-28 首轮：10.6.3 `unvirtualizedResources` 被拒。
> - 12-29 第二轮：10.6.3 再次被拒 + 新增 10.1.21「有游戏功能，请在游戏类别下新建游戏」。
> - 旧产品是「应用」建的，属性页类别下拉里没有「游戏」，改不了 → 按报告要求**新建一个「游戏」产品**。
> 逐页照抄见 `PASTE-SHEET.md`。

---

## 0. 新提交和上次的 5 个不同（先知道）

| 项 | 旧提交 | 这次 |
|---|---|---|
| 产品 | 旧应用 `9NRB4TDL2VFK` | **新建「游戏」产品**（新名字、新 Identity） |
| 类别 | 实用工具 + 工具 | **游戏 + 流派「其他」** |
| 受限能力 | runFullTrust + unvirtualizedResources | **只有 runFullTrust**（manifest 已删另一个） |
| 商店版默认游戏目录 | `%APPDATA%\.minecraft`（与官方启动器共用） | **`%USERPROFILE%\HPCL\minecraft`**（不在 AppData，不被 MSIX 虚拟化，卸载不删） |
| 市场 | 全球 | **不勾中国**（游戏要 ISBN 版号，没有） |

代码侧已改好（commit `95edd87`）：`store/AppxManifest.xml`、`Metadata.java`、`GameDirectoryManager.java`、i18n、
`CERT-NOTES.txt`、`STORE-LISTING.md`、`RUNFULLTRUST-STATEMENT.txt`。

---

## 1. 建「游戏」产品 → 拿 Identity

1. Partner Center → 应用和游戏 → **新建产品 → 游戏**。
2. 保留名称按顺序试：`HPCL Launcher` → `HPCL 启动器` → `HPCL` → `KJLLin HPCL` → `HPCL Craft Launcher`。
3. 产品标识页抄下 **Package/Identity/Name**（新值，形如 `KJLLin.XXXXXX`）、**Publisher**、**PublisherDisplayName**。
4. 把 Identity Name 给助手 → 他改 GitHub 变量 `STORE_IDENTITY_NAME`（`STORE_PUBLISHER` 若变了也改）。
5. 设备家族可用性：只勾 **Windows 10/11 桌面**，不勾 Xbox（勾了要 Xbox Live 创意者计划）。

## 2. 出包

GitHub `KJLLin/HPCL-Lite` → Actions → **Build Microsoft Store package (MSIX)** → Run workflow →
`sign` 不勾、`version` 留空 → 跑完下载两个 artifact（x64 / arm64，未签名）。

## 3. 逐页填写

按 `PASTE-SHEET.md` 走：包 → 定价和可用性 → 属性 → 年龄分级 → 商店列表（中/英）→ 提交选项。

## 4. 时间

- 首次：1–5 个工作日，一般 1–3 天
- 被拒会有邮件 + 认证报告，照报告改完可重新提交

## 5. 常见被拒 + 这次怎么防

| 拒绝码 | 含义 | 这次情况 |
|---|---|---|
| `10.1.21` 类别不符 | 有游戏功能却没在游戏类别 | **这次直接是游戏产品**（旧的那条已解决） |
| `10.6.3` 受限能力 | unvirtualizedResources 被拒 | **已从包里删掉**，不再申请 |
| `10.1.1` 缺少必要信息 | 描述/截图信息不足 | STORE-LISTING 已写全 |
| `10.1.4` 隐私政策缺失或不符 | 有联网但没隐私政策 | PRIVACY.md 已列全部域名 |
| `10.2.6` 未授权商标 | 名字/图标蹭 Minecraft | 产品名无 Minecraft，无 Mojang 素材 |
| `10.8.1` 管理员权限 / 不安全 | 权限说明不清 | 认证备注 + runFullTrust 理由已写清 |
| `11.2` 未通过 WACK | 包本身有问题 | 无签名依赖、MinVersion 正确 |

## 6. 通过之后

- 商店链接：`https://apps.microsoft.com/detail/<新产品ID>`
- 更新走 Microsoft Store，应用内不自更新（`Metadata.STORE_MODE` 已短路）

## 7. 以后发新版

1. 改代码 push main
2. Actions → store-msix → Run workflow → sign=false，version 留空（自动 `1.0.0.<run>`）
3. 下载 2 个 artifact → 新产品里「新提交」上传
4. 版本号只增第 4 段，别跳段、别回退
