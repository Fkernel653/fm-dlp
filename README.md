# fm-dlp — Python CLI wrapper over yt-dlp

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=fff&style=for-the-badge)](https://python.org)
[![PyPI](https://img.shields.io/pypi/v/fm-dlp?style=for-the-badge&logo=pypi&logoColor=fff&label=PyPI&color=007ec6)](https://pypi.org/project/fm-dlp)
[![License](https://img.shields.io/badge/License-AGPLv3-00b96b?style=for-the-badge&logo=gnu&logoColor=white)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-9cf?style=for-the-badge)](<>)
[![Ruff](https://img.shields.io/badge/Code%20Style-Ruff-ff69b4?logo=ruff&logoColor=fff&style=for-the-badge)](https://docs.astral.sh/ruff)
[![Download](https://img.shields.io/badge/Which%20file%20to%20download%3F-FF6F00?style=for-the-badge&logo=github&logoColor=fff)](https://github.com/Fkernel653/fm-dlp/releases/latest)

**fm-dlp** is a CLI tool for searching YouTube/YTMusic and downloading audio/video from [1000+ sites](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md)

### About the name

- **`fm`** — _FuckMusic_, in the spirit of **fsociety** from _Mr. Robot_. The project was originally created for downloading music.
- **`-dlp`** — from **yt-dlp**, indicating that fm-dlp uses [yt-dlp](https://github.com/yt-dlp/yt-dlp) as its core engine.

So **fm-dlp** = _FuckMusic downloader powered by yt-dlp_.

### Development Status

> [!IMPORTANT]
> Until version 5, this project will be written with the help of AI — [DeepSeek](https://www.deepseek.com/). The author does not want to spend time improving this <u>Python</u> project. Version 5 will be a complete rewrite in **Rust** — see [fm-dlp-core-rs](https://codeberg.org/Fkernel653/fm-dlp-core-rs) or [fm-dlp-core-rs (GitHub mirror)](https://github.com/Fkernel653/fm-dlp-core-rs).

---

## Table of Contents

- [Quick Start](#quick-start)
- [Requirements](#requirements)
- [Color Output](#color-output)
- [Commands](#commands)
  - [`config`](#config)
  - [`search`](#search)
  - [`download`](#download)
- [Examples](#examples)
  - [Search Examples](#search-examples)
  - [Basic Download](#basic-download)
- [Search Output Examples](#search-output-examples)
  - [Format Elements](#format-elements)
- [License & Acknowledgments](#license--acknowledgments)

---

## Quick Start

```bash
pip install fm-dlp      # Python 3.11+ & FFmpeg required
fm-dlp config ~/path    # Set download directory
fm-dlp search "query"   # Search tracks
fm-dlp download "URL"   # Download audio/video
```

---

## Requirements

- **Python 3.11+** — required by `yt-dlp`
- **FFmpeg** — Requires for audio/video processing. Install via:
  - **macOS:** `brew install ffmpeg`
  - **Linux:**
    - **Debian:** `sudo apt install ffmpeg`
    - **Fedora:** `sudo dnf install ffmpeg`
    - **Arch Linux:** `sudo pacman -S ffmpeg`
  - **Windows:** Download from [ffmpeg.org](https://ffmpeg.org/download.html#build-windows) and add to PATH

> If `ffmpeg` is not on your `PATH`, you can point fm-dlp directly to it with `-fp`/`--ffmpeg-path` (see [`download`](#download)).

---

## Color Output

By default, fm-dlp uses colored output for better readability. To disable colors globally, use the `--no-color` flag **before** the command:

```bash
fm-dlp --no-color config ~/path
fm-dlp --no-color search "query"
fm-dlp --no-color download "URL"
```

---

## Commands

### `config`

Configure the default download directory path.

```bash
fm-dlp config <path> [OPTIONS]
```

| Option                | Default      | Description                                                                                                                               |
| --------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `path`                | **Required** | Default directory path where downloaded files will be saved. Use absolute path for best results (e.g., '/home/user/Music' or 'C:\Music'). |
| `-q`, `--quiet`       | `False`      | Suppress output messages.                                                                                                                 |
| `-C`, `--config-file` | `None`       | Path to a custom JSON config file. Overrides the platform-specific default.                                                               |

**Config Location:**

- **Windows:** `%LOCALAPPDATA%/fm-dlp/config.json`
- **macOS:** `~/Library/Application Support/fm-dlp/config.json`
- **Linux:** `~/.config/fm-dlp/config.json`

> To use a config file at a custom location, pass `-С`/`--config-file /path/to/config.json` to the `download` command.

---

### `search`

Search for music tracks, albums, or videos on YouTube/YTMusic.

```bash
fm-dlp search <query> [OPTIONS]
```

| Option             | Default      | Description                                               |
| ------------------ | ------------ | --------------------------------------------------------- |
| `query`            | **Required** | Search query string                                       |
| `-l`, `--limit`    | `10`         | Maximum number of results to return                       |
| `-v`, `--yt-video` | `False`      | Search for YouTube videos instead of music tracks         |
| `-a`, `--album`    | `False`      | Search for albums instead of individual tracks            |
| `-r`, `--raw`      | `False`      | Output results in raw format (Python dict representation) |
| `-u`, `--only-url` | `False`      | Output only the URLs without any formatting               |

---

### `download`

Download audio or video content from supported platforms (YouTube, YTMusic, and 1000+ sites).

```bash
fm-dlp download <urls> [OPTIONS]
```

| Option                    | Default         | Choices                                                                                                                                   | Description                                                                                                                                                                                      |
| ------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `url`                     | **Required**    | —                                                                                                                                         | Single URL or comma/space-separated list of URLs. Can also be a path to a text file containing URLs (one per line).                                                                              |
| `-c`, `--codec`           | `None`          | `mp3`, `aac`, `flac`, `m4a`, `opus`, `vorbis`, `wav`, `alac`                                                                              | Audio codec.                                                                                                                                                                                     |
| `-cc`, `--container`      | `None`          | `mp4`, `mov`, `mkv`, `webm`, `avi`, `flv`                                                                                                 | Video container.                                                                                                                                                                                 |
| `-K`, `--kbps`            | `None`          | `64`, `128`, `192`, `256`, `320`                                                                                                          | Audio bitrate in kbps. Higher bitrate = better quality but larger file size.                                                                                                                     |
| `-Q`, `--quality`         | `None`          | `best`, `worst`, `2160p`, `1440p`, `1080p`, `720p`, `480p`, `360p`, `240p`, `144p`, or custom height (e.g., `720`)                        | Video quality preset.                                                                                                                                                                            |
| `-j`, `--jobs`            | `min(5, cpu)`   | `1` … `cpu_count` (e.g. `1-8` on an 8-core machine)                                                                                       | Maximum number of concurrent downloads. Increase for faster batch downloads. Capped at the detected number of CPU cores.                                                                         |
| `-q`, `--quiet`           | `False`         | —                                                                                                                                         | Suppress yt-dlp output messages. Errors will still be shown.                                                                                                                                     |
| `--no-warnings`           | `False`         | —                                                                                                                                         | Suppress yt-dlp warnings. Errors will still be shown.                                                                                                                                            |
| `--no-metadata`           | `False`         | —                                                                                                                                         | Disable embedding metadata (title, artist, album) and thumbnail into audio files.                                                                                                                |
| `-k`, `--keep`            | `False`         | —                                                                                                                                         | Keep the original downloaded file after conversion/post-processing. Useful when you want to retain both the original and converted versions.                                                     |
| `-s`, `--save`            | `False`         | —                                                                                                                                         | Saving settings (except URL).                                                                                                                                                                    |
| `-u`, `--use-config`      | `False`         | —                                                                                                                                         | Use saved parameters from config file as defaults.                                                                                                                                               |
| `-p`, `--path`            | Configured path | —                                                                                                                                         | Custom download directory path. Uses configured default if not specified.                                                                                                                        |
| `-fp`, `--ffmpeg-path`    | `None`          | —                                                                                                                                         | Path to ffmpeg binary or directory containing ffmpeg. Passed to yt-dlp as ffmpeg_location. If omitted, yt-dlp searches PATH.                                                                     |
| `-C`, `--config-file`     | `None`          | —                                                                                                                                         | Path to a custom JSON config file. Overrides the platform-specific default.                                                                                                                      |
| `-v`, `--only-video`      | `False`         | —                                                                                                                                         | Download a video file without audio track (video-only). Useful for editing, re-encoding, or when audio is not needed.                                                                            |
| `-P`, `--playlist`        | `False`         | —                                                                                                                                         | Expand playlist URLs into individual videos before downloading. Disable for faster startup when URLs are single videos.                                                                          |
| `--cookies`               | `None`          | `brave`, `chrome`, `chromium`, `edge`, `opera`, `vivaldi`, `whale`, `firefox`, `safari`, or a path to a cookies file (e.g. `cookies.txt`) | Path to cookies file for authenticated downloads, or browser name to extract cookies from browser.                                                                                               |
| `-r`, `--remote`          | `None`          | `github`, `npm`                                                                                                                           | Download external JavaScript components for bypassing anti-bot protections (e.g., JS challenges). `github` — download from yt-dlp GitHub repository, `npm` — download from NPM package registry. |
| `-S`, `--subtitles`       | `False`         | —                                                                                                                                         | Download subtitles for the video. Use `--subtitle-langs` to specify languages.                                                                                                                   |
| `-Sl`, `--subtitle-langs` | `None`          | Comma-separated language codes, e.g. `en,ru,ja`                                                                                           | Comma-separated subtitle language codes.                                                                                                                                                         |
| `-eS`, `--embed-subs`     | `False`         | —                                                                                                                                         | Embed subtitles into the video container (requires FFmpeg).                                                                                                                                      |
| `-aS`, `--auto-subs`      | `False`         | —                                                                                                                                         | Include auto-generated subtitles (in addition to manually uploaded ones).                                                                                                                        |
| `-y`, `--ytdlp-args`      | `None`          | Dict as a string, e.g. `'{"retries": 3}'`                                                                                                 | Extra yt-dlp options as a dict object. Merged last; `postprocessors` are extended, other keys override.                                                                                          |

> **CPU Detection:** When parsing the `download` command, fm-dlp automatically detects the number of CPU cores on your system. The `--jobs` option is capped at this value to prevent overloading your system. If detection fails, a fallback value is used instead.

**Audio Codec Details:**

- **Lossy:** `mp3` (universal), `aac` (Apple), `m4a` (Apple), `opus` (modern web) - smaller files
- **Lossless:** `flac` (high quality), `wav` (uncompressed), `alac` (Apple lossless) - larger files
- **Recommended:** `opus` for best quality/size ratio, `flac` for archival

**Video Container Details:**

- **`mp4`** — Most compatible container; widely supported by players, browsers, and devices.
- **`mkv`** — Open, flexible container; supports many codecs and subtitle tracks.
- **`webm`** — Web-optimized container; ideal for streaming and embedding in browsers.
- **`mov`** — Apple QuickTime container; native for macOS/iOS ecosystems.
- **`avi`** — Legacy Windows container; broad compatibility with older software.
- **`flv`** — Legacy Flash video container; mainly for archival or legacy playback.

> Container and audio codec are selected independently: if only `-cc`/`--container` is specified, the best available audio codec is chosen automatically for that container. Use `-c`/`--codec` to override it manually. When `-v`/`--only-video` is used, no audio track is downloaded at all, so `-c`/`--codec` and `-K`/`--kbps` have no effect.

---

## Examples

<details>
<summary>Search Examples</summary>

Search for tracks, albums, and videos:

```bash
# Search for tracks on YouTube Music
fm-dlp search "Flatsound - A Dream" --limit 1

# Search for albums
fm-dlp search "Somewhere in the Distance, Somewhere Toward the Mountains" --album --limit 1

# Search for videos on YouTube
fm-dlp search "Andrey Kurpatov" --yt-video
```

</details>

<details>
<summary>Basic Download</summary>

Download a track from YouTube Music:

```bash
fm-dlp download https://music.youtube.com/watch?v=DVDiOMoW0wU
```

**With custom settings:**

```bash
# High-quality MP3 with metadata (long flags)
fm-dlp download "URL" --kbps 320 --codec mp3

# 1080p MP4 video (short flags)
fm-dlp download "URL" -Q 1080p -cc mp4

# Batch download from file (mixed)
fm-dlp download urls.txt -j 3 --keep

# Use saved config and browser cookies (mixed)
fm-dlp download "URL" -u --cookies chrome

# Download subtitles and embed them (short flags)
fm-dlp download "URL" -S -Sl "en,ru" -eS

# Video-only download in 720p (long flags)
fm-dlp download "URL" --only-video --quality 720p --container mkv

# Audio with custom ffmpeg path and no metadata (mixed)
fm-dlp download "URL" -c flac -K 256 --no-metadata -fp /usr/bin/ffmpeg

# Playlist expansion with extra yt-dlp args (mixed)
fm-dlp download "URL" -P -y '{"retries": 3}'
```

<details>
<summary>Example Output</summary>

```text
Starting: https://music.youtube.com/watch?v=DVDiOMoW0wU

[youtube] Extracting URL: https://music.youtube.com/watch?v=DVDiOMoW0wU
[youtube] DVDiOMoW0wU: Downloading webpage
[youtube] DVDiOMoW0wU: Downloading tv samsung client config
[youtube] DVDiOMoW0wU: Downloading player 1ba5f3ca-tcl
[youtube] DVDiOMoW0wU: Downloading tv samsung player API JSON
[youtube] DVDiOMoW0wU: Downloading visionos player API JSON
[youtube] [jsc:deno] Solving JS challenges using deno
[youtube] DVDiOMoW0wU: Downloading m3u8 information
[info] DVDiOMoW0wU: Downloading 1 format(s): 616+251
[hlsnative] Downloading m3u8 manifest
[hlsnative] Total fragments: 25
[download] Destination: /home/user/A Dream.f616.mp4
[download] 100% of   10.71MiB in 00:00:01 at 7.88MiB/s
[download] Destination: /home/user/A Dream.f251.webm
[download] 100% of    2.55MiB in 00:00:00 at 11.55MiB/s
[Merger] Merging formats into "/home/user/A Dream.webm"
Deleting original file /home/user/A Dream.f616.mp4 (pass -k to keep)
Deleting original file /home/user/A Dream.f251.webm (pass -k to keep)

Success: https://music.youtube.com/watch?v=DVDiOMoW0wU
```

</details>
</details>

---

## Search Output Examples

Examples of formatting search results from different sources. Click each example to expand.

<details>
<summary>YTMusic (Track)</summary>

```
    1. A Dream
        ├─ Somewhere in the Distance, Somewhere Toward the Mountains
        ├─ Flatsound
        ├─ 4,6M │ 2:51
        └─ https://music.youtube.com/watch?v=DVDiOMoW0wU
          ──────────────────────────────────────────────────

    N. Title
        ├─ Album
        ├─ Artist
        ├─ Views │ Duration
        └─ URL
           ──────────────────────────────────────────────────
```

</details>

<details>
<summary>YTMusic (Album)</summary>

```
    1. Somewhere in the Distance, Somewhere Toward the Mountains
        ├─ Flatsound
        ├─ 2019
        └─ https://music.youtube.com/playlist?list=OLAK5uy_np11TrSf2DNWB8EcFp8X4pKqGCbSiS_zQ
           ──────────────────────────────────────────────────

    N. Title
        ├─ Artist
        ├─ Year
        └─ URL
           ──────────────────────────────────────────────────
```

</details>

<details>
<summary>YouTube (Video)</summary>

```
    1. flatsound | a dream
        ├─ flatsound
        ├─ 970,989 │ 2:51
        └─ https://youtu.be/GMY8w08VEM0
           ──────────────────────────────────────────────────

    N. Title
        ├─ Artist
        ├─ Views │ Duration
        └─ URL
           ──────────────────────────────────────────────────
```

</details>

---

### Format Elements

| Element            | Description                               |
| ------------------ | ----------------------------------------- |
| `N.`               | Sequential number of search result        |
| `Title`            | Track, album, or video title              |
| `Artist`           | Artist or channel name                    |
| `├─└─│`            | Tree branch characters                    |
| `Views │ Duration` | View count and length (MM:SS or HH:MM:SS) |
| `URL`              | Direct link to content                    |
| `───`              | Visual separator line                     |

---

## License & Acknowledgments

[AGPL-3.0-or-later License](LICENSE) — Built with:

| Library                                             | Purpose                      | License                                                                    |
| :-------------------------------------------------- | :--------------------------- | :------------------------------------------------------------------------- |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp)          | Video/Audio downloader       | [Unlicense](https://github.com/yt-dlp/yt-dlp/blob/master/LICENSE)          |
| [mutagen](https://github.com/quodlibet/mutagen)     | Audio metadata handling      | [GPL-2.0-or-later](https://github.com/quodlibet/mutagen/blob/main/COPYING) |
| [ytmusicapi](https://github.com/sigma67/ytmusicapi) | Unofficial YouTube Music API | [MIT](https://github.com/sigma67/ytmusicapi/blob/main/LICENSE)             |

**Author:** Fkernel653 — [Codeberg](https://codeberg.org/Fkernel653) • [GitHub](https://github.com/Fkernel653)

**Project:** [Codeberg](https://codeberg.org/Fkernel653/fm-dlp.git) • [GitHub](https://github.com/Fkernel653/fm-dlp.git) • [PyPI](https://pypi.org/project/fm-dlp)
