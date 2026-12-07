# Reynard · Safari icon

This repo mirrors the source of [minh-ton/reynard-browser](https://github.com/minh-ton/reynard-browser) and replaces the app icon with an iOS 15 Safari-style icon.

- `.github/workflows/sync-upstream.yml` checks upstream every 6 hours (you can also run it from the Actions tab). When upstream `main` changes, it brings in the new code, puts the icon back, and commits.
- `.safari-icon/icon-1024.png` is the icon. It replaces `icon.png`, `icon-dark.png` and `icon-tint.png` in `browser/Reynard/Resources/Assets.xcassets/AppIcon.appiconset`. `mkicon.py` redraws it.
- `.safari-icon/UPSTREAM_SHA` is the upstream commit currently mirrored.
- Upstream's own build workflows are left out, so nothing builds here automatically.

All app code belongs to its upstream author.
