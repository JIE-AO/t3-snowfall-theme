# Snowfall · 雪夜

A quiet winter theme for **T3 Code** — subtle snowfall, a thin snow ridge, and icy corners that fade while you type.

给 T3 Code 的黑色雪夜主题：轻柔飘雪、薄积雪、双层输入框，以及输入时淡出的冰霜。

> Built upon [Obsidian Prism](https://github.com/RMvdesi/obsidian-prism) by **RMvdesi**, via the [unofficial T3 port](https://github.com/1033573017-byte/t3-obsidian-prism) by **1033573017-byte**. Snowfall modifications by **JIE-AO**, 2026-12-05. Distributed under **GPL-3.0-only**; see [LICENSE](LICENSE), [NOTICE](NOTICE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
>
> 配色配置基于 Obsidian Prism 及其 T3 移植版；原作者 RMvdesi，移植作者 1033573017-byte，雪夜主题修改由 JIE-AO 完成。本项目为非官方衍生主题。

![Snowfall theme preview](assets/preview.png)

> Preview shows a standalone theme demo, not a real conversation. Independent community theme; not affiliated with T3 Code or Antigravity.

## Download & install / 下载与安装

1. Download the **[complete release ZIP](https://github.com/JIE-AO/t3-snowfall-theme/releases/download/v1.0.1/Snowfall-Theme-v1.0.1.zip)** and extract it. It includes the theme, full corresponding source and license notices. Import `snowfall.json` from that folder. The [JSON](https://github.com/JIE-AO/t3-snowfall-theme/releases/download/v1.0.1/snowfall.json) and legal documents are also available individually on the same release page.
2. In T3 Code open **Settings → Appearance → Add a theme**.
3. Choose the JSON file under **“or import a file” → Choose files**, then **Add theme**.
4. Select **Snowfall · 雪夜** and use **Dark** appearance.

中文：下载完整 ZIP 并解压，保留其中的许可和署名文件 → 导入 `snowfall.json` → T3 Code **设置 → 外观 → 添加主题** → 选择 JSON 文件 → 添加并选择 **Snowfall · 雪夜**，使用深色模式。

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

## Provenance & license / 来源与许可

The combined theme distribution is provided under **[GPL-3.0-only](LICENSE)**, with upstream attribution notices retained in [NOTICE](NOTICE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The original upstream documents are also preserved byte-for-byte under [licenses/upstream](licenses/upstream). See [UPSTREAM.json](UPSTREAM.json) for the pinned source revision.

- **Inherited configuration:** theme palette from the Obsidian Prism T3 port by 1033573017-byte, derived from Obsidian Prism by RMvdesi. This project does not bundle their injectors, WebGL engines, mascots or telemetry modules.
- **Snowfall contributions:** winter CSS, snow/mountain artwork, independently generated crystal textures, build tooling and preview. The visual development referenced Antigravity screenshots and inspected implementation behavior; it was not a strict clean-room process. No extracted proprietary Antigravity code or artwork is distributed here.
- **Modification date:** 2026-12-05. See [CHANGELOG.md](CHANGELOG.md).
- **Non-endorsement:** this is not an official Obsidian Prism release and is not affiliated with or endorsed by RMvdesi, 1033573017-byte, Google LLC or T3 Tools. Third-party names and marks are not licensed by this repository.

Version **1.0.1 corrects the initial release's mistaken MIT-only package label and missing upstream notices**. It does not purport to relicense upstream material under MIT or revoke valid earlier MIT grants for independently authored contributions. The incomplete 1.0.0 download assets have been superseded; use the latest release.

中文：1.0.1 补齐了此前遗漏的配色来源、GPL 许可、原作者/移植作者署名及第三方通知。它并不代表取得了 Google 对外观的授权，也不构成法律上的不侵权保证。请保留全部许可与署名文件后再分发。

## Corresponding source

The complete release ZIP includes `src/base-theme.json`, `build.py`, editable SVGs, theme CSS, preview source, and all license/notice files. Running `python3 build.py` regenerates `snowfall.json`, `snowfall.css` and the corner SVGs. Python is a build-time tool only; the installed theme has no JavaScript runtime.

The theme is provided **without warranty**; see [LICENSE](LICENSE). For redistribution, preserve the license and attribution chain and follow the GPL requirements.
