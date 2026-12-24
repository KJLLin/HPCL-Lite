# 审核员说明 / Notes for certification

提交时把下面内容粘贴到 **提交选项 → 认证备注（Notes for certification）**。这一段直接影响审核员能否顺利测完，请保留英文部分。

---

## English (paste this into Notes for certification)

```
HPCL is a third-party game launcher for Minecraft: Java Edition. It does NOT contain,
bundle, download or redistribute the game itself, any game assets, or any account
credentials other than what the user enters on Microsoft's own sign-in page.

1. What the app does
   - Manages multiple game instances, installs loaders (Forge/NeoForge/Fabric/Quilt)
     and mods, then starts the game the user already owns.
   - It is not a store, not a subscription service, and not a game itself.

2. How to test WITHOUT a Minecraft account
   - On first launch the launcher opens its main page directly; no sign-in is required
     to browse.
   - Settings > Account (账户) > Add > "Local account" (本地账户) creates an offline
     profile that is enough to walk through instance management, download pages,
     theme switching and settings.
   - Microsoft sign-in only adds online profile/skin features. The OAuth consent screen
     is hosted by Microsoft (login.microsoftonline.com); review credentials are not
     needed to verify the app's functionality or compliance.

3. Permissions
   - The package declares only runFullTrust, which every packaged desktop (Win32)
     application requires. The app requests no camera, microphone, location or
     broadFileSystemAccess capability.
   - It writes only to %LOCALAPPDATA%\HPCL and to the game directory the user chooses.

4. Why it does not self-update
   - Store builds disable the in-app update channel entirely. Updates are delivered by
     Microsoft Store; the app contains no bootstrapper that downloads and replaces its
     own package.

5. Naming and trademarks
   - The product name "HPCL" does not contain the Minecraft or Mojang marks.
   - Minecraft is referenced in the description only to state compatibility, together
     with the required notice: NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR
     ASSOCIATED WITH MOJANG.
   - No Mojang or Microsoft logos, icons or game artwork are used in the package or the
     Store listing.

6. Licensing
   - Open source under GNU GPL v3.0. Corresponding source:
     https://github.com/KJLLin/HPCL-Launcher
   - The full license text ships inside the package as LICENSE.txt.

7. Package format
   - Win32 desktop app packaged as MSIX (jpackage app-image + makeappx), x64,
     minimum Windows 10 1809.
```

---

## 中文对照（自查用，不必提交）

| 审核关注点 | 我们的答复 |
| --- | --- |
| 是否分发游戏本体 | 否。启动器只下载 Mojang 官方 CDN 的版本清单与资源，且用的是用户自己的授权 |
| 是否提供盗版/离线破解 | 否。微软账户走官方 OAuth；本地账户仅用于单机与测试，不提供正版身份 |
| 为什么要 runFullTrust | 打包的 Win32 桌面应用必需，否则无法启动 jpackage 生成的 exe |
| 为什么要联网 | 登录、下载版本、搜索模组；不联网也能进入界面并使用本地账户 |
| 会不会自己更新 | 不会。`HPCLUpdateManager` 在商店构建中被 `Metadata.STORE_MODE` 短路 |
| 商标合规 | 产品名不含商标；描述含 Mojang 要求的固定声明；无官方素材 |
| 开源合规 | GPLv3，源码公开，许可证随包 |

## 审核可能追问的两点（提前准备）

1. **“启动器是否属于政策 10.1 的‘访问其他游戏目录’？”**
   是，因此提交时**必须选择“游戏”类别**；选“工具/开发”会被要求改类，来回至少一周。

2. **“描述里出现 Minecraft 是否算商标滥用？”**
   允许，但必须是次要描述、不能作为名称，且必须带免责声明。Mojang 给出的正面例子是
   “Kotoba Miners: A Minecraft server for …”，反面例子是 “Minecraft – the ultimate …”。
   我们的写法与正面例子一致。