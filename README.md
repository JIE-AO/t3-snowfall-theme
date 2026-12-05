# Snowfall · 雪夜

A quiet winter theme for **T3 Code** — subtle snowfall, a thin snow ridge, and icy corners that fade while you type.

给 T3 Code 的黑色雪夜主题：轻柔飘雪、薄积雪、双层输入框，以及输入时淡出的冰霜。

![Snowfall theme preview](assets/preview.png)

> Preview shows a standalone theme demo, not a real conversation. Independent community theme; not affiliated with T3 Code or Antigravity.

## Download & install / 下载与安装

1. Download **[snowfall.json](https://github.com/JIE-AO/t3-snowfall-theme/releases/latest/download/snowfall.json)**. You only need this one file.
2. In T3 Code open **Settings → Appearance → Add a theme**.
3. Choose the JSON file under **“or import a file” → Choose files**, then **Add theme**.
4. Select **Snowfall · 雪夜** and use **Dark** appearance.

中文：下载 `snowfall.json` → T3 Code **设置 → 外观 → 添加主题** → 选择 JSON 文件 → 添加并选择 **Snowfall · 雪夜**，使用深色模式。

If using a localized or newer T3 release, labels may differ. To uninstall, switch to a built-in theme, then remove this theme from Appearance.

## Features

- Black and graphite surfaces, with a compact double-layer composer.
- Soft snow particles above the composer.
- Thin snow ridge: ~1.8 CSS px average, fixed-size contour at different widths.
- Independently generated crystal textures and localized rim reflections.
- Frost fades when the input has text and restores more slowly when cleared.
- A monochrome mountain and greeting on the new-conversation screen.
- Supports the system’s reduced-motion preference.

## Scope & limitations / 使用范围

- Intended for **desktop/web T3 Code in dark mode**. Mobile themes are not supported by T3's theme system.
- Validation target: **T3 Code (Beta) 0.1.13 on macOS**. Other app releases, Windows and Linux are not verified.
- Input fading uses **empty / non-empty state**, not character-by-character fading.
- Snow is a CSS animation and a static ridge; there is no interactive snow accumulation or shake-off simulation.
- Some selectors depend on T3's composer structure; app updates may require a theme update.
- No scripts, accounts, network requests, API keys or external assets are required by the theme. Images are embedded in the JSON.

中文：仅深色桌面/网页主题。输入淡化按“有无文字”触发；积雪不会动态堆积。系统开启“减少动态效果”时会减少动画。T3 更新后如输入框结构变化，主题可能需要适配。

## Build from source

Python 3.10+; standard library only:

```sh
python3 build.py
```

`src/base-theme.json` contains the editable theme and embedded original snow/mountain artwork. `build.py` independently generates corner crystal networks and inserts them into `snowfall.json`. `snowfall.css` is supplied for inspection; import the JSON, not the CSS.

## Inspiration & license

Inspired by quiet winter interfaces and Antigravity's seasonal visual treatment. The public package uses independently generated artwork and contains no extracted Antigravity source code or assets. Names belong to their respective owners. The standalone preview is illustrative.

Theme code and artwork in this repository are released under the [MIT License](LICENSE).
