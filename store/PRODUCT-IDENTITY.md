# Partner Center 产品标识（HPCL）

这份文件记录商店侧的真实标识，打包时必须与之逐字符一致。这些值都是公开标识，不是密钥，可以提交进仓库。

| 字段 | 值 |
| --- | --- |
| 产品名称 | HPCL |
| 类别 | 游戏 |
| Store ID | `9P2JJV11G0TD` |
| `Package/Identity/Name` | `KJLLin.HPCL` |
| `Package/Identity/Publisher` | `CN=A6C847FE-BB33-4771-ABA7-5579EFDED0D0` |
| `Package/Properties/PublisherDisplayName` | `KJLLin` |
| Package Family Name (PFN) | `KJLLin.HPCL_anb6ktd0q0qcj` |
| Package SID | `S-1-15-2-818353840-3022926322-1975505791-271736116-2263863569-2349484670-1541031523` |

## 已配置的仓库变量

| 类型 | 名称 | 值 |
| --- | --- | --- |
| Variable | `STORE_IDENTITY_NAME` | `KJLLin.HPCL` |
| Variable | `STORE_PUBLISHER` | `CN=A6C847FE-BB33-4771-ABA7-5579EFDED0D0` |
| Secret | `HPCL_MS_CLIENT_ID` | 已配置（公共客户端 ID，构建时写入 jar 的 `hmcl.microsoft.auth.id`） |

## 版本规则

MSIX 版本是四段数字，每次提交必须严格大于上一次，否则 Partner Center 直接拒绝：

```
1.0.0.0  → 下一次 1.0.0.1 或 1.0.1.0
```

**Lite 走自己的版本线，从 1.0.0 起，不跟随标准版 HPCL 的 3.17.x。** 商店首发即 `1.0.0.0`。

工作流默认用 `versionRoot + "." + GITHUB_RUN_NUMBER` 生成（`versionRoot=1.0.0` → `1.0.0.87` 这样），天然递增。手动触发时填 `-f version=1.0.1.0` 可以指定任意更高的版本。

## 上传步骤

1. Partner Center → 应用和游戏 → HPCL → **开始提交**
2. 左侧「包」→ 上传 `HPCL-1.0.0.0-x64.msix`
   - 上传后等待“包已接受”，页面会显示包版本与架构，并自动比对 Identity
3. 「定价和可用性」「属性」「年龄分级」逐页填写（类别选**游戏**）
4. 「商店列表」按 `STORE-LISTING.md` 粘贴中英文案
5. 「提交选项 → 认证备注」粘贴 `REVIEW-NOTES.md` 里的英文段
6. 点「提交以进行认证」，通常 1–3 个工作日

## 常见拒绝原因对照

| 提示 | 原因 | 处理 |
| --- | --- | --- |
| `The package identity name does not match` | Name 不一致 | 检查 `STORE_IDENTITY_NAME` 变量 |
| `The publisher name does not match` | Publisher 大小写或少了 `CN=` | 整段复制，别手打 |
| `Package version must be greater than the last submitted version` | 版本没递增 | 重跑工作流（run number 会变） |
| 审核：`we could not sign in` | 缺 `HPCL_MS_CLIENT_ID` | 配置 Secret 后重新打包 |

## 微软登录的客户端 ID

`HMCL/build.gradle.kts` 会读取构建环境里的 `HPCL_BUILD_MICROSOFT_CLIENT_ID`，写入 jar 的 `hmcl.microsoft.auth.id`。CI 用 Secret `HPCL_MS_CLIENT_ID` 注入。

值必须是一个 **UUID 格式的公共客户端 ID**（`8-4-4-4-12` 十六进制），注册方式：

1. Azure Portal → Microsoft Entra ID → 应用注册 → 新注册
2. 受支持的账户类型选「任何组织目录中的账户和个人 Microsoft 账户」
3. 重定向 URI 选「公共客户端/本机」→ `http://localhost:51949/callback`
4. 在「身份验证」里允许公共客户端流
5. 复制「应用程序（客户端）ID」，配到仓库 Secret `HPCL_MS_CLIENT_ID`

本仓库已于 2026-12-24 配置该 Secret，`assets/hmcl.properties` 中的 `hmcl.microsoft.auth.id` 已随之写入，构建产物无需再改。