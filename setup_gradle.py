#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
setup_gradle.py - 下载 Gradle Wrapper，准备构建环境
运行: python setup_gradle.py
"""
import os, urllib.request, zipfile, stat, sys

BASE = os.path.dirname(os.path.abspath(__file__))

GRADLE_VERSION = "8.5"
GRADLE_ZIP_URL = f"https://services.gradle.org/distributions/gradle-{GRADLE_VERSION}-bin.zip"
GRADLE_ZIP = os.path.join(BASE, f"gradle-{GRADLE_VERSION}-bin.zip")
GRADLE_DIR = os.path.join(BASE, "gradle-dist")

WRAPPER_JAR_URL = "https://github.com/gradle/gradle/raw/v8.5.0/gradle/wrapper/gradle-wrapper.jar"
WRAPPER_DIR = os.path.join(BASE, "gradle", "wrapper")

def download(url, dest):
    print(f"下载: {url}")
    print(f"  -> {dest}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
        total = 0
        while True:
            chunk = r.read(65536)
            if not chunk: break
            f.write(chunk)
            total += len(chunk)
            sys.stdout.write(f"\r  {total//1024} KB")
            sys.stdout.flush()
    print(f"\n  完成: {os.path.getsize(dest)//1024} KB")

# 创建 gradle/wrapper 目录
os.makedirs(WRAPPER_DIR, exist_ok=True)

# 写 gradle-wrapper.properties
props = f"""distributionBase=GRADLE_USER_HOME
distributionPath=wrapper/dists
distributionUrl=https\\://services.gradle.org/distributions/gradle-{GRADLE_VERSION}-bin.zip
zipStoreBase=GRADLE_USER_HOME
zipStorePath=wrapper/dists
"""
with open(os.path.join(WRAPPER_DIR, "gradle-wrapper.properties"), "w") as f:
    f.write(props)
print("gradle-wrapper.properties 已写入")

# 下载 gradle-wrapper.jar
jar_path = os.path.join(WRAPPER_DIR, "gradle-wrapper.jar")
if not os.path.exists(jar_path):
    # 使用备用下载源
    jar_urls = [
        "https://raw.githubusercontent.com/gradle/gradle/v8.5.0/gradle/wrapper/gradle-wrapper.jar",
        "https://downloads.gradle.org/distributions/gradle-wrapper.jar",
    ]
    for url in jar_urls:
        try:
            download(url, jar_path)
            break
        except Exception as e:
            print(f"  失败: {e}")
else:
    print(f"gradle-wrapper.jar 已存在")

# 写 gradlew (Linux/Mac shell script)
gradlew_content = '''#!/usr/bin/env sh
CLASSPATH=$APP_HOME/gradle/wrapper/gradle-wrapper.jar
exec "$JAVACMD" $DEFAULT_JVM_OPTS $JAVA_OPTS $GRADLE_OPTS "-Dorg.gradle.appname=$APP_BASE_NAME" -classpath "$CLASSPATH" org.gradle.wrapper.GradleWrapperMain "$@"
'''

# 写 gradlew.bat (Windows)
gradlew_bat = f"""@rem Gradle startup script for Windows
@if "%DEBUG%"=="" @echo off
set DIRNAME=%~dp0
set APP_BASE_NAME=%~n0
set APP_HOME=%DIRNAME%

set CLASSPATH=%APP_HOME%\\gradle\\wrapper\\gradle-wrapper.jar

for /f "usebackq delims=" %%i in (`"%JAVA_HOME%\\bin\\java.exe" -version 2^>^&1 ^| findstr /i version`) do set JAVA_VERSION=%%i
echo Using: %JAVA_HOME%\\bin\\java.exe

"%JAVA_HOME%\\bin\\java.exe" -classpath "%CLASSPATH%" org.gradle.wrapper.GradleWrapperMain %*
"""

with open(os.path.join(BASE, "gradlew"), "w", newline="\n") as f:
    f.write(gradlew_content)

with open(os.path.join(BASE, "gradlew.bat"), "w", newline="\r\n") as f:
    f.write(gradlew_bat)

print("gradlew / gradlew.bat 已生成")
print("\n=== 准备完成 ===")
print(f"接下来在 GitHub 上按照 README.md 操作即可自动构建 APK")
