# 十万个大魔王 APK 打包方案

## 方法一：GitHub Actions 全自动（推荐，免费，5分钟出APK）

1. 在 GitHub 创建一个新仓库（免费账号即可）
2. 把 `apk-build/` 目录下所有文件上传到仓库
3. 把 `game_mobile.html` 重命名为 `index.html`，放进 `apk-build/www/` 目录并上传
4. 进入仓库 → Actions → 点击 "Build APK" → Run workflow
5. 等待约 5 分钟，下载 APK

## 方法二：PWABuilder 在线打包

1. 先用电脑开 server.js（`node server.js`）
2. 用手机或电脑访问 https://www.pwabuilder.com
3. 输入你电脑的IP地址，如 http://192.168.x.x:7788/game_mobile.html
4. 点击"Start" → 选择 Android → 下载 APK

## 方法三：Gonative.io（最简单，只需URL）

1. 把 `game_mobile.html` 上传到任意网盘（如 GitHub Pages）
2. 访问 https://gonative.io/
3. 粘贴 URL → 生成 APK
