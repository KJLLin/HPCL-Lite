# HPCL 的 Microsoft Store 构建（Store 极速版）

这个目录把 HPCL 打包成一个可以直接上传到 Partner Center 的 **MSIX**。它不改变启动器功能，只解决四件商店要求的事：

| 问题 | 普通绿色版 | Store 版的处理 |
| --- | --- | --- |
| 用户要有 Java 17+ | 需要自行安装 | jlink 裁剪出自带运行时，**免装 Java**，体积约为完整 JDK 的 1/3 |
| 数据写在程序旁边 | 写在 `.hpcl` 目录 | MSIX 安装目录只读，改写到 `%LOCALAPPDATA%\HPCL` |
| 启动器自己检查更新并替换自身 | GitHub Releases 热更新 | 商店版直接短路，更新交给 Microsoft Store |
| 需要代码签名证书 | 自签或买证书 | MSIX 由微软重新签名，**不用买证书** |

> “极速”在这里指**安装快、启动不用等 Java 环境、包体小**，而不是削减功能。功能与绿色版一致（登录、实例、模组、整合包、导出）。

## 一、先拿到三个身份值

Partner Center → 你的产品 → **产品标识（Product identity）**，复制：

| 字段 | 示例 | 用途 |
| --- | --- | --- |
| `Package/Identity/Name` | `12345KJLLin.HPCL` | 打包参数 `-IdentityName` |
| `Package/Identity/Publisher` | `CN=8b1f2c3d-…` | 打包参数 `-Publisher` |
| `Publisher display name` | `KJLLin` | 打包参数 `-PublisherDisplayName` |

**这三个值必须与打包参数逐字符一致**，否则上传时验证失败（错误通常写作 “The publisher name doesn't match” 或 “Invalid package identity name”）。

## 二、本地构建（Windows 10/11）

前置：JDK 21 **带 JavaFX**（Zulu FX 或 Liberica Full）、Python 3 + Pillow、Windows SDK（提供 `makeappx.exe`）。

```powershell
# 1. 构建启动器 JAR
.\gradlew.bat :HMCL:shadowJar

# 2. 打包 MSIX
.\store\make-msix.ps1 `
  -JarPath (Get-ChildItem HMCL\build\libs\HPCL-*.jar | Select-Object -First 1).FullName `
  -Version 3.17.1.0 `
  -IdentityName 12345KJLLin.HPCL `
  -Publisher "CN=00000000-0000-0000-0000-000000000000" `
  -PublisherDisplayName KJLLin
```

产物：`build/store/HPCL-3.17.1.0-x64.msix`。

脚本做了 6 步：`jlink` 生成裁剪运行时 → `jpackage` 生成原生 `HPCL.exe` → 生成全部磁贴图标 → 组装包目录 → 填充 `AppxManifest.xml` → `makeappx` 出包。加 `-KeepLayout` 可保留中间目录排查问题。

## 三、用 GitHub Actions 构建（推荐，因为你的本机是 Win7）

仓库已带 `.github/workflows/store-msix.yml`，在 `windows-latest` 上跑完整链路，不用本地装 SDK。

配置三处后手动触发 workflow：

| 类型 | 名称 | 值 |
| --- | --- | --- |
| Secret | `HPCL_MS_CLIENT_ID` | 微软登录用的 Entra 公共客户端 ID（不配的话商店版无法登录正版） |
| Variable | `STORE_IDENTITY_NAME` | `12345KJLLin.HPCL` |
| Variable | `STORE_PUBLISHER` | `CN=…` |

运行完在 Artifacts 下载 `HPCL-msix-<version>`。

## 四、上传与提交

1. Partner Center → 你的产品 → **包（Packages）** → 上传 `.msix`
2. 填「定价与可用性」「属性」「年龄分级」→ 类别选 **游戏**
3. 「商店列表」按 `STORE-LISTING.md` 粘贴文案（中文 + 英文）
4. 「提交选项 → 认证备注」粘贴 `REVIEW-NOTES.md` 的英文段
5. 提交认证，通常 1–3 个工作日

## 五、以后发版

每次提交必须满足：

- MSIX 版本号是**四段**且**高于**上一次（`3.17.1.0` → `3.17.1.1` → `3.17.2.0`）
- 重新跑一次打包（不要复用旧包，签名与哈希会变）
- 版本号第四段建议直接用 CI 的 `GITHUB_RUN_NUMBER`（workflow 已默认这样做）

## 六、常见失败与原因

| 报错 | 原因 | 处理 |
| --- | --- | --- |
| `The publisher name doesn't match` | `-Publisher` 与产品标识不一致 | 从产品标识页整段复制，注意 `CN=` 和大小写 |
| `Invalid package identity name` | `-IdentityName` 抄错 | 形如 `数字+发布者.产品`，不含空格 |
| `Package version must be greater` | 版本没递增 | 抬高第四段 |
| `Image ... is not valid` | 图标尺寸或格式不对 | 用 `store/make_assets.py` 生成，别手动改扩展名 |
| 启动即崩、日志目录不存在 | 数据目录仍指向只读包目录 | 确认 `-Dhpcl.store=true` 已通过 `--java-options` 传入 |
| 审核说“应用自行更新” | 商店构建里更新器没被短路 | 确认 `Metadata.STORE_MODE` 生效（见下） |

## 七、Store 模式在代码里做了什么

| 位置 | 行为 |
| --- | --- |
| `Metadata.STORE_MODE` | `-Dhpcl.store=true` 或检测到安装在 `WindowsApps` 下时为 `true` |
| `Metadata.HMCL_LOCAL_HOME` | Store 模式下指向 `%LOCALAPPDATA%\HPCL`，避免写只读目录 |
| `Launcher` | Store 模式跳过 `HPCLUpdateManager.init()` |
| `HPCLUpdateManager.checkNow` | Store 模式直接返回并提示“由 Microsoft Store 提供更新” |

## 八、GPLv3 与商店的合规

HPCL 是 GPLv3 项目，上架商店需要满足：

1. **随包提供许可证** —— 打包脚本已把 `LICENSE` 复制为包内 `LICENSE.txt`；
2. **提供对应源码** —— 商店列表里放源码链接，且发布的 tag 与包版本对应；
3. **不附加额外限制** —— 商店条款不得用来限制用户依 GPL 享有的权利，因此别在列表里写“禁止再分发”。

这三条都是可做到的；风险点不在 GPL 本身，而在于**一旦有人投诉，微软会先下架再让你解释**，所以源码链接和 tag 要保持可访问。

## 九、与绿色版共存

Store 版与 GitHub 绿色版是**两个不同的包标识**，可以同时安装。它们共用 `%APPDATA%\.hpcl` 里的配置（MSIX 会把这个目录虚拟化到包私有位置），因此设置不会互相污染，但你在绿色版里配好的实例列表不会自动出现在商店版里——这是预期行为。

如果希望商店版**完全独立**，把 `Metadata` 里 Store 模式下的 `HMCL_USER_HOME` 也指向 `%LOCALAPPDATA%\HPCL\home` 即可（一行改动）。