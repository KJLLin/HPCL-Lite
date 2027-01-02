# HPCL 隐私政策 / Privacy Policy

最后更新：2027-01-02

本政策适用于通过 Microsoft Store 分发的 **HPCL**（以下称“本应用”）。本应用由 KJLLin 与 QinYibo2013 以开源方式开发和维护，是非官方社区项目，与 Mojang Studios、Microsoft 没有隶属或背书关系。

> This policy covers HPCL as distributed through the Microsoft Store. HPCL is an unofficial community launcher and is not affiliated with or endorsed by Mojang Studios or Microsoft.

## 一、我们不收集的信息

- 不收集遥测、设备标识、崩溃统计或使用行为数据。
- 不内置广告 SDK、第三方统计 SDK 或用户画像组件。
- 不上传你的游戏目录、存档、日志、截图或服务器地址。
- Microsoft Store 版本不会向 GitHub 或任何更新服务器上传本机信息，也不会自行下载安装包更新自身；商店版本由 Microsoft Store 负责更新。

## 二、仅保存在本机的内容

下列数据只写入本机磁盘，不会由本应用回传：

| 内容 | 位置 | 用途 |
| --- | --- | --- |
| 启动器设置、实例列表 | 商店版：Windows 为本应用分配的私有应用数据区；安装版：`%APPDATA%\.hpcl` | 记住你的配置 |
| 日志 | 商店版：同一个私有应用数据区里的 logs 目录；安装版：`%LOCALAPPDATA%\HPCL\logs` | 本地排障，可由你自行删除 |
| 账户令牌 | 本机账户数据库（与设置在同一个位置） | 免重复登录；令牌不会离开本机，除非你主动发起需要它的请求 |
| 游戏文件、存档、模组 | 商店版默认 `%USERPROFILE%\HPCL\minecraft`，或你选择的游戏目录 | 启动与管理游戏 |

卸载应用时，商店版会把上述私有应用数据区（设置、日志、缓存与账户令牌）一并删除；安装版卸载只移除程序，`%LOCALAPPDATA%\HPCL` 与 `%APPDATA%\.hpcl` 会保留。无论哪个版本，游戏目录中的文件都会保留，如不再需要请自行删除。

## 三、联网请求及其目的

本应用只在完成你发起的功能时联网，请求直接发往对应服务，不经过自建中转服务器：

| 服务 | 何时请求 | 发送内容 |
| --- | --- | --- |
| Microsoft 账户 / Xbox Live（`login.microsoftonline.com`、`*.live.com`） | 你添加微软账户时 | OAuth 授权请求；授权在微软官方页面完成，本应用不接触密码 |
| Minecraft 服务 API（`api.minecraftservices.com`、`api.mojang.com`） | 登录、获取皮肤与档案 | 访问令牌 |
| Mojang 资源与版本清单（`launchermeta.mojang.com`、`piston-meta.mojang.com`、`libraries.minecraft.net`、`resources.download.minecraft.net`） | 安装或启动游戏 | 版本号、文件校验请求 |
| Mojang Java 运行时（`piston-data.mojang.com`） | 你同意自动补装 Java 时 | 运行时清单与文件的校验请求 |
| BMCLAPI 镜像（`bmclapi2.bangbang93.com`） | 系统语言为简体中文时，作为上述 Mojang 文件的默认下载源 | 与直连 Mojang 相同的请求；每个文件仍按官方清单的 SHA-1 校验，镜像无法替换内容。可在「设置 → 下载」改为直连 |
| Modrinth | 你搜索或下载模组、整合包时 | 搜索关键词、项目 ID |
| 你填写的认证服务器（外置登录） | 你使用外置账户时 | 该服务自身要求的凭据 |
| 你加入的多人服务器 | 你启动游戏并连接时 | 由游戏本身发送 |

其中 OAuth 客户端 ID 是公开标识，不包含任何密钥。CurseForge 若需要 API Key，仅存在于官方构建中，不会暴露你的个人凭据。

## 四、儿童

本应用不面向 13 岁以下儿童单独提供服务，也不收集任何年龄信息。Microsoft Store 的购买与下载由 Microsoft 账户体系管理。

## 五、你的控制权

- 可在应用内删除账户，删除后本机保存的对应令牌被清除。
- 可直接删除本应用的本地数据区（商店版为 Windows 分配的私有应用数据区，安装版为 `%LOCALAPPDATA%\HPCL`）与游戏目录来清除全部本地数据。
- 可在系统设置中限制本应用的后台与网络权限。

## 六、第三方

本应用使用 JavaFX 等开源组件，这些组件不收集数据。你通过本应用访问的第三方服务（Mojang、Modrinth、你加入的服务器）适用其各自的隐私政策。

## 七、变更与联系

政策变更会更新本文件顶部的日期。问题请通过以下渠道反馈：

- 问题追踪：https://github.com/KJLLin/HPCL-Launcher/issues
- 源代码：https://github.com/KJLLin/HPCL-Launcher

## 八、许可

本应用按 GNU GPL v3.0 分发，完整许可证文本随安装包提供，也可在 <https://www.gnu.org/licenses/gpl-3.0.html> 查阅。Minecraft 是 Mojang Studios 的商标。