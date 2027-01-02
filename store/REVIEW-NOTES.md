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
   - It is not a store and not a subscription service.

2. How to test WITHOUT a Minecraft account
   - On first launch the launcher opens its main page directly; browsing instances,
     the download pages, themes and settings needs no sign-in at all.
   - Microsoft sign-in is the only account type in this build (offline profiles were
     removed on purpose). The OAuth consent screen is hosted by Microsoft
     (login.microsoftonline.com); our code never sees the password.
   - Starting the game itself requires a Microsoft account that owns Minecraft: Java
     Edition, so review credentials are not needed to verify UI or compliance.
   - Reviewers who need to see the launch path can ask us for a test account instead
     of creating one.

3. Permissions
   - runFullTrust is the only capability requested; the package asks for no restricted
     capability (no unvirtualizedResources, no camera, microphone, location or
     broadFileSystemAccess).
   - Launcher settings, accounts, caches, logs and downloaded Java runtimes stay in the
     package's own AppData container.
   - Game instances, mods and saves live in %USERPROFILE%\HPCL\minecraft, a plain
     folder under the user profile (outside AppData, so it is not virtualized); the
     game can read and write it and uninstalling HPCL does not delete it.
   - No other location is written.

4. Java runtime (downloaded on demand, only after the user agrees)
   - The package contains a trimmed runtime (jlink) that runs the launcher UI only.
     The JDK used to run Minecraft is NOT bundled and never redistributed.
   - Before any download the launcher scans JDKs already installed on the machine,
     including the runtime folders of the official Minecraft Launcher, so a machine
     that has already run the official launcher needs no download at all.
   - When no suitable JDK exists, the launcher asks first. The dialog names the Java
     version the game needs, says the download is about 200 MB and comes from Mojang's
     official runtime catalogue (piston-meta.mojang.com), and states that what is
     downloaded is the runtime, not game content. Nothing is fetched until the user
     presses Yes.
   - If the user declines, the launch stops and the app offers two manual installs:
     Microsoft Build of OpenJDK (learn.microsoft.com/java/openjdk/download) and
     Eclipse Temurin (adoptium.net). The next launch picks either one up through the
     ordinary JDK scan, so declining is not a dead end.
   - Nothing is installed system-wide, no administrator rights are requested, and no
     registry values are created; the JDK stays inside the app's own folder.
   - Reviewers testing offline: this one optional step needs a connection. Everything
     else (browsing, settings, themes) works offline.

5. What the launcher downloads, and from where
   - A launcher has to fetch the files of the version the user selects. HPCL does what
     the official Minecraft Launcher does; every file is one the user is already
     entitled to with their own Microsoft account.
   - Official sources (used outside mainland China, and always as the fallback):
       launchermeta.mojang.com / piston-meta.mojang.com   version manifests
       libraries.minecraft.net                             libraries
       resources.download.minecraft.net                    assets
       piston-data.mojang.com                              Java runtimes
   - On machines whose system locale is zh-CN the default download source is BMCLAPI
     (bmclapi2.bangbang93.com), a long-standing community mirror of those same Mojang
     files, because the Mojang CDN is slow or unreachable from mainland China. Mojang's
     hosts remain the fallback, and Settings -> Download source lets the user pick
     "official" or "mirror" explicitly. Nothing is hidden: the setting is in the UI.
   - Integrity: each file is verified against the SHA-1 published in the official
     Mojang version manifest before it is used, so a mirror cannot substitute content.
   - The package itself ships no game jar, no asset index, no launcher_profiles.json and
     no account database. It never redistributes game files.
   - Mods come from api.modrinth.com / cdn.modrinth.com and only when the user searches
     for or installs one.

6. Why it does not self-update
   - Store builds disable the in-app update channel entirely. Updates are delivered by
     Microsoft Store; the app contains no bootstrapper that downloads and replaces its
     own package.

7. Naming and trademarks
   - The product name "HPCL" does not contain the Minecraft or Mojang marks.
   - Minecraft is referenced in the description only to state compatibility, together
     with the required notice: NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR
     ASSOCIATED WITH MOJANG.
   - No Mojang or Microsoft logos, icons or game artwork are used in the package or the
     Store listing.

8. Licensing
   - Open source under GNU GPL v3.0. Corresponding source:
     https://github.com/KJLLin/HPCL-Launcher
   - The full license text ships inside the package as LICENSE.txt.

9. Package format
   - Win32 desktop app packaged as MSIX (jpackage app-image + makeappx).
   - Two packages are uploaded, one per architecture: x64 and arm64. Store delivers
     only the one that matches the device.
   - Minimum Windows 10 1809 (10.0.17763.0).
```

---

## 中文对照（自查用，不必提交）

| 审核关注点 | 我们的答复 |
| --- | --- |
| 是否分发游戏本体 | 否。启动器只下载 Mojang 官方 CDN 的版本清单与资源，且用的是用户自己的授权 |
| 是否提供盗版/离线破解 | 否。商店版只保留微软账户登录，离线档案入口已移除；不存在绕过授权的路径 |
| 为什么要 runFullTrust | 打包的 Win32 桌面应用必需，否则无法启动 jpackage 生成的 exe |
| 为什么没有 unvirtualizedResources | 受限能力两次被 Store 拒（10.6.3），已从包里删掉；商店版默认游戏目录改到 `%USERPROFILE%\HPCL\minecraft`，不放 AppData，所以不需要该能力 |
| 为什么要联网 | 登录、下载版本、搜索模组；不联网也能进入界面管理已有实例 |
| 为什么要下载 Java | 包内只有跑界面用的裁剪运行时。下载前先扫本机已有 JDK（含官方启动器那份）；确实没有时才弹窗询问，说明来源（Mojang 官方运行时清单）、体积（约 200MB）和用途，用户点"是"才下载，装进 `%LOCALAPPDATA%\HPCL\java`。点"否"则中止启动并给出手动安装入口（Microsoft Build of OpenJDK / Eclipse Temurin），不写系统目录、不需要管理员 |
| 会不会自己更新 | 不会。`HPCLUpdateManager` 在商店构建中被 `Metadata.STORE_MODE` 短路 |
| 从哪些域名下载 | 版本清单/资源/库/Java 一律校验 Mojang 官方清单里的 SHA-1。大陆系统语言下默认走 BMCLAPI 镜像（Mojang CDN 在国内经常超时），Mojang 官方域名作为兜底，设置里可手动切换官方/镜像 |
| 商标合规 | 产品名不含商标；描述含 Mojang 要求的固定声明；无官方素材 |
| 开源合规 | GPLv3，源码公开，许可证随包 |

## 审核可能追问的两点（提前准备）

1. **“启动器是否属于政策 10.1 的‘访问其他游戏目录’？”**
   是，因此提交时**必须选择“游戏”类别**；选“工具/开发”会被要求改类，来回至少一周。

2. **“描述里出现 Minecraft 是否算商标滥用？”**
   允许，但必须是次要描述、不能作为名称，且必须带免责声明。Mojang 给出的正面例子是
   “Kotoba Miners: A Minecraft server for …”，反面例子是 “Minecraft – the ultimate …”。
   我们的写法与正面例子一致。