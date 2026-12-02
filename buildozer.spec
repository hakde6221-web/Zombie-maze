[app]
title = Zombie Maze
package.name = zombiemaze
package.domain = com.zombiemaze.game
source.dir = .
source.include_exts = py,png,jpg,mp3,wav,json,txt
source.exclude_dirs = bin,.buildozer,.git,tools
version = 1.0

[buildozer]
log_level = 2
warn_on_root = 0

[app:android]
android.release_artifact = apk
android.debug_artifact = apk
android.archs = arm64-v8a
android.orientation = landscape
android.accept_sdk_license = True
requirements = python3,pygame
p4a.branch = master
