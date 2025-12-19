[app]
title = Python Messenger
package.name = pymessenger
package.domain = com.yourname
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,json,txt
version = 1.0.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0
presplash.color = #2C3E50

source.exclude_exts = .pyc,.git,.gitignore,.vscode,__pycache__,tests,.DS_Store,*.bak,*.log

android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE,WAKE_LOCK,VIBRATE
android.api = 31
android.minapi = 21
android.sdk = 31
android.ndk = 23b
android.ndk_api = 21
android.arch = armeabi-v7a,arm64-v8a
android.num_cores = 4
android.skip_build_dependencies = False
android.accept_sdk_license = True
android.debuggable = True

[buildozer]
log_level = 2
warn_on_root = 1