[app]
title = Weather App
package.name = weatherapp
package.domain = org.weatherapp

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0
requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
