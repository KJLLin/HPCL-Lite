# HPCL-Lite 微软商店提交清单

面向 `KJLLin.HPCL`（Store ID `9NRB4TDL2VFK`）的**首次**提交。开发者账号主体是家长，
所以整个提交流程由**家长登录** Partner Center 操作，你在旁边核对字段。

---

## 0. 提交前 5 分钟

| 检查项 | 值 | 说明 |
|---|---|---|
| 要上传的包 | `HPCL-1.0.0.0-x64.msix`<br>`HPCL-1.0.0.0-arm64.msix` | **未签名**版本，微软认证时用自家证书重签 |
| Identity Name | `KJLLin.HPCL` | 必须与预留一致，不一致会被拒包 |
| Publisher | `CN=A6C847FE-BB33-4771-ABA7-5579EFDED0D0` | 逐字符一致，大小写敏感 |
| Version | `1.0.0.0` | 首次提交，无障碍 |
| PublisherDisplayName | `KJLLin` | |
| 截图 | 5 张 1366×768 PNG | `store-shots/01-home.png` … `05-settings.png` |

> **不要上传自签名包。** `HPCL-1.0.0.0-x64.msix` 在 `dist/1.0.0-unsigned/` 下那个才是提交用的；
> `dist/1.0.0/` 下带证书的是留给自己测机的。

---

## 1. 登上 Partner Center

1. 打开 <https://partner.microsoft.com/dashboard>
2. **家长账号登录**（就是注册开发者账号时那个微软账号）
3. 若提示「验证身份」，按提示走短信/邮箱验证

---

## 2. 打开应用草稿

左侧 **应用和游戏** → 列表里找 **HPCL**（Store ID `9NRB4TDL2VFK`）→ 点进去 → **开始提交**。

---

## 3. 包（Packages）— 最容易出错的一页

1. 点 **浏览文件**，选 `HPCL-1.0.0.0-x64.msix` 上传
2. 等它解析完，页面出现一张包信息卡，核对三行：
   - **包标识名称** `KJLLin.HPCL`
   - **发布者** `CN=A6C847FE-BB33-4771-ABA7-5579EFDED0D0`
   - **版本** `1.0.0.0`，体系结构 `x64`
3. 再点 **浏览文件**，上传 `HPCL-1.0.0.0-arm64.msix`，核对体系结构显示 `ARM64`
4. 两行都出现、都是绿勾「已接受」才算完
5. 页面下方若问 **「此提交是否需要安装包」**，保持默认

**报错对照**

| 报错 | 原因 | 处理 |
|---|---|---|
| `Package identity doesn't match the reserved identity` | 包里的 Identity 和预留不一致 | 这不会发生，我们的包已核过；真出现就说明传错文件 |
| `The package publisher does not match` | 传了自签名包或证书主体不符 | 换成 `dist/1.0.0-unsigned/` 里的 |
| `Package version is lower than the last published version` | 版本回退 | 首发不会遇到；以后改 build 号只在第 4 段递增 |

---

## 4. 定价和可用性（Pricing and availability）

- **价格**：免费
- **市场**：全选（默认）。中国大陆市场保留，不额外限制
- **可见性**：公开
- **发行日期**：通过认证后尽快
- 「停止获取」不勾

---

## 5. 属性（Properties）

- **类别**：游戏 → **工具**（不要选「游戏」本体，会被当成游戏审）
- **子类别**：可留空
- **系统要求**：最低 Windows 10 版本 `10.0.17763.0`（包里已写）；内存建议填 4 GB
- **是否包含用户生成内容**：是（模组可加载）
- **无障碍**：按实际情况勾，没有专门适配就不勾

---

## 6. 年龄分级（Age ratings）

点 **开始问卷**，国家/地区选**中国 + 美国**（两大市场各一份），然后按下面答：

| 问题 | 答案 | 理由 |
|---|---|---|
| 是否含暴力、血腥、性、裸体、粗俗语言、毒品、赌博 | **否** | 启动器本身不含游戏内容 |
| 是否含用户间在线互动 | **是** | 可连多人服务器 |
| 是否允许用户分享个人信息 | **否** | 无社交功能 |
| 是否含用户生成内容（UGC） | **是** | 可安装第三方模组 |
| 是否含内购 | **否** | 完全免费 |
| 是否含广告 | **否** | |

答完系统给分级（预计 **12+** 或 **13+**，因为在线互动），确认接受。

---

## 7. 商店列表（Store listing）

语言至少填 **中文（简体）** 和 **英语（美国）** 两份，内容直接抄 `store/STORE-LISTING.md`。

**中文字段**

| 字段 | 值 |
|---|---|
| 产品名称 | `HPCL` |
| 简短描述 | 见 STORE-LISTING「简短描述（中文）」 |
| 完整描述 | 见 STORE-LISTING「完整描述（中文）」 |
| 关键词 | `启动器, 模组管理, 整合包, Java 版` |
| 隐私政策 URL | `https://github.com/KJLLin/HPCL-Lite/blob/main/store/PRIVACY.md` |
| 支持 URL | `https://github.com/KJLLin/HPCL-Lite/issues` |
| 网站 | `https://github.com/KJLLin/HPCL-Launcher` |
| 版权 | `© 2026 KJLLin` |
| 许可条款 | `https://github.com/KJLLin/HPCL-Lite/blob/main/LICENSE`（GPLv3） |

**英文字段**：对应抄 STORE-LISTING 英文段，关键词 `launcher, mod manager, modpack, java edition, game launcher, forge, fabric`。

**包装盒图 / 应用图标**：商店列表页要单独传一张 **300×300 PNG**，这个**不在包里**（包里那个
`StoreLogo.png` 是 50×50，只给开始菜单用）。用 `store/HPCL-StoreIcon-300.png`，
要重新生成就 `python3 store/gen-store-icon.py`——它调的是 `config/launcher/gen_logo.py`
同一个绘制函数，所以和包内图标同源同比例，不会出现"商店一个样、开始菜单另一个样"。

**截图**：上传 5 张，顺序 `01-home` → `02-account` → `03-download` → `04-mods` → `05-settings`。
每张配一句说明（STORE-LISTING 的「截图清单」里有现成的）。

> 截图必须是 1366×768 或更大，我们正好卡在最小值上，不会再被压。

---

## 8. 提交选项（Submission options）

**认证备注（Notes for certification）** 粘下面这段，**1984 字符**，在 2000 上限内：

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
~200 MB download is a runtime from Mojang's runtime catalogue, not game content.
Nothing is fetched until Yes; declining offers Microsoft OpenJDK or Eclipse Temurin.

DOWNLOADS: game files come from Mojang hosts, with BMCLAPI as the default mirror on
zh-CN systems (Mojang's CDN is slow there). Mojang stays the fallback; Settings lets
the user force either. Every file is checked against the SHA-1 in the official
manifest, so a mirror cannot substitute content. No self-update - the Store
delivers updates.

TRADEMARKS: HPCL contains no Mojang marks. Minecraft appears only to state
compatibility, with: NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED
WITH MOJANG. No Mojang/Microsoft logos or artwork. GPLv3.
```

**测试账号**：选 **「不需要」**。应用不登录也能看完所有界面。

**监管通知 / 备注**：留空。

**受限能力复议（提交 2 起）**：首次提交因 `10.6.3` 拒了 `unvirtualizedResources`
（缺支持联系方式/开发者网站 URL）。重提前先到 属性 → 支持信息 补填网站与支持联系，
再把 `unvirtualizedResources` 理由整段换成 `store/CAPABILITY-APPEAL.md` 里的复议版，
其余不动，概述页点「重新提交」。详见 `store/CAPABILITY-APPEAL.md`。

---

## 9. 提交

点 **提交以进行认证** → 确认页核对包数量（2 个）和截图数量（5 张）→ 确认。

提交后状态会依次走：
`已提交` → `认证中` → `发布中` → `已发布`

---

## 10. 审核要多久

- **首次提交**：通常 **1–5 个工作日**，多数 1–3 天
- **后续更新**：多数 **1–3 个工作日**，不是每次都要一周
- 被拒会收到邮件 + Partner Center 里的「认证报告」，按报告改完可以直接重新提交，不用重排队太久

**常见被拒原因和我们的应对**

| 拒绝码 | 含义 | 我们为什么不会踩 |
|---|---|---|
| `10.1.1` 缺少必要信息 | 描述/截图信息不足 | STORE-LISTING 已写全 |
| `10.1.4` 隐私政策缺失或不符 | 有联网但没隐私政策 | PRIVACY.md 已列全部域名 |
| `10.2.6` 使用了未授权商标 | 名字/图标蹭 Minecraft | 产品名 HPCL，无 Mojang 素材 |
| `10.4.1` 不是它能做的事却声称能做 | 描述越界 | 描述只说「启动器」 |
| `10.8.1` 需要管理员权限 / 不安全 | 权限说明不清 | 认证备注写清两个 Capability 用途 |
| `11.2` 未通过 Windows 应用认证工具包 | 包本身有问题 | 无签名依赖、MinVersion 正确 |
| `10.6.3` 受限能力被拒 | 理由不足，缺支持联系/开发者 URL | 首次（12-28）已被拒过一次 unvirtualizedResources；复议文本与步骤见 `store/CAPABILITY-APPEAL.md` |

---

## 11. 通过之后

- 商店链接：`https://apps.microsoft.com/detail/9NRB4TDL2VFK`
- **你自己电脑上装了 `1.0.0.0` 自签名测试包，直接装商店版会冲突**（同 Identity 不同签名），
  先在「设置 → 应用」里卸载测试包，再从商店装
- 商店版更新走 Microsoft Store，应用内不自更新（已按此设计）

---

## 12. 以后发新版

1. 改代码 push 到 `main`
2. Actions → `store-msix` → Run workflow → `sign=false`，version 留空（自动派生成 `1.0.0.<run>`）
3. 下载两个 artifact，上传到 Partner Center 的**新提交**（不是覆盖旧包）
4. 版本号只递增第 4 段，别跳段也别回退