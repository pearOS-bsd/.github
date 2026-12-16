<div align="center">

<img src="logo.png" width="128" alt="pearOS logo">

# pearOS BSD

**A Mac-style desktop that runs on FreeBSD — and runs real Mac apps.**

[![Website](https://img.shields.io/badge/website-pearos.xyz-30d158?style=for-the-badge&logo=safari&logoColor=white)](https://pearos.xyz)
[![FreeBSD](https://img.shields.io/badge/built%20on-FreeBSD-ab2b28?style=for-the-badge&logo=freebsd&logoColor=white)](https://www.freebsd.org)
[![Repos](https://img.shields.io/badge/repositories-66-0a84ff?style=for-the-badge&logo=github&logoColor=white)](https://github.com/orgs/pearOS-bsd/repositories)
![Visitors](https://komarev.com/ghpvc/?username=pearOS-bsd&label=Visitors&color=ff9f0a&style=for-the-badge)

<img src="desktop.jpg" width="92%" alt="The pearOS desktop: menu bar, Finder window, Dock">

</div>

---

## In one minute

**pearOS BSD** is an open-source implementation of macOS on **FreeBSD**. It is not a look-alike: it follows Apple's APIs, ABI, wire protocols, file formats and preference files, so that real Mac apps can run on it.

It is a **Developer Preview** and a work in progress, not a system for daily use.

What exists today:

- 🧠 a FreeBSD kernel module (**darwinator**) and a loader (**dyld**, built from Apple's open source) that run Mach-O programs,
- 🪟 a **window server** (WindowServer + SkyLight) that draws windows, menus, blur and Liquid Glass,
- 🖥️ a desktop: **Dock, menu bar, Control Center, Spotlight, Notification Center, login window, Terminal, TextEdit**, and the **Finder** (the Cocoa Finder, running on Apple's real AppKit),
- 🧰 the **background services** a Mac needs (preferences, Launch Services, icons, notifications, Wi‑Fi…),
- 💿 a bootable **USB / VM image** (UEFI) built from these repositories.

> **Apple's files are not included.** Apple's frameworks, fonts and system libraries are taken from *your own Mac* by [macdeps](https://github.com/pearOS-bsd/macdeps) (scripts only) and put on a second disk. Without that disk the image starts a simpler desktop built from open-source parts. Our own code is **BSD-2-Clause**.

---

## New on 16 December 2026

All of this is merged into the main branches and tested in a virtual machine. It is a development image, not a release.

- ✅ **All 38 Finder scenarios pass.** One full run on an image built on 16 December, on an otherwise idle machine; the screen was clean afterwards.
- 🪟 **Move & Resize and edge drags:** the window manager looked for the window under the pointer among only the first 64 windows it had seen, so edge drags tiled nothing after a long session. It now looks at all of them.
- ⏱️ **No lost wake-ups:** messages the kernel sends itself now wake the port set that listens for them, not only the port. Before, a program could answer seven seconds late and some window commands were lost.
- ⌨️ **The keyboard goes back** to the previous window of the same program when the window that has it goes away.
- ❓ **Not verified:** only one full run on the new image; the window manager's build check on the Mac runner was still queued; a tile animation can take up to seven seconds on a loaded machine and we do not know why.

<img src="desktop-dec16.jpg" alt="The pearOS desktop after the full test run">

---

## New on 14–15 December 2026

All of this is merged into the main branches. It works in a virtual machine; the downloadable image can lag behind.

- 🔊 **Sound:** our own `coreaudiod` plays sound for the Core Audio from your Mac, two programs at once, and records. Not tried on real sound hardware.
- 🔉 **Volume keys and banner:** the keys change the level and show a banner. Tested with simulated key presses, no physical keyboard yet; the banner is drawn without glass for now.
- 🎛️ **Control Center clicks:** clock, Wi‑Fi item, sound output list, Sound slider and Escape work. No notification list yet, the tiles can fill slowly, previous / next in Now Playing do nothing.
- 🖼️ **Quick Look:** a picture now shows in the preview; the keys after it are still unreliable.
- 🌋 **Metal (experimental, off by default):** shaders can be compiled from source at run time (`newLibraryWithSource:`).
- 🪟 **Finder and boot fixes:** closed windows are released, new windows no longer come up empty after long sessions, and a slow first start no longer gets the window server killed.
- 🚧 **In development, not available:** a first window drawn with no Apple file at all (separate branch).

| Quick Look picture preview | Control Center |
|---|---|
| <img src="quickpic.jpg" alt="Quick Look panel showing a picture"> | <img src="cctiles.jpg" alt="Control Center panel with tiles and sliders"> |
| **Sound output list** | **Volume banner** (test session, plain background, no glass yet) |
| <img src="output.jpg" alt="Sound output list"> | <img src="volume.jpg" alt="Volume banner on an empty test screen"> |

---

## How the pieces fit

```mermaid
flowchart TB
    A["🍏 A Mac app (TextEdit, Stickies…)"] --> O["open — starts the app"]
    O --> K["AppKit — buttons, text, windows"]
    K --> S["SkyLight — how apps talk to the screen"]
    S --> W["WindowServer — draws everything"]
    D["d — background services"] --- K
    X["darwinator + dyld — let FreeBSD run Mac programs"] --- O
    W --> F["🐚 FreeBSD"]
    X --> F
```

---

## Where we are (December 2026)

A current development image boots from UEFI in a virtual machine (virtio GPU) and starts the desktop; with the cache disk from your own Mac it runs the Cocoa Finder in a Liquid Glass look (Light by default; Dark, Light or Auto from Control Center), with the Dock, Spotlight, Control Center, Notification Center, Get Info and a partly working Quick Look.

An automated end-to-end test drives the Finder like a user: in the last complete run, on a development image (built 16 December), **all 38 scenarios passed** and the screen was clean afterwards. The run was done on an otherwise idle machine. It is a development image, not a release.

Known open problems:

- Quick Look arrow keys, Cmd‑Y and minimising pass in the automated test, but nobody has tried them by hand yet.
- On a busy machine the screen was once left with pieces of old windows (cause not found; it did not happen in the last run on an idle machine).
- No installer, no web browser, no System Settings yet.
- Metal is experimental and off by default; GPU acceleration, Wi‑Fi and Bluetooth have been tried on very little real hardware.

The details, with the evidence for every Apple behaviour we copy, are in [docs](https://github.com/pearOS-bsd/docs). The product page is [pearos.xyz/bsd](https://pearos.xyz/bsd).

---

## The repositories (in plain words)

| | Repository | What it is |
|---|---|---|
| 🧠 | [**darwinator**](https://github.com/pearOS-bsd/darwinator) | Teaches FreeBSD to run programs made for a Mac. |
| 🧬 | [**dyld**](https://github.com/pearOS-bsd/dyld) | The loader side: starts Mac programs and finds their libraries. |
| 📥 | [**macdeps**](https://github.com/pearOS-bsd/macdeps) | Brings what Apple owns from *your own* Mac (scripts only). |
| 🔌 | [**IOKit**](https://github.com/pearOS-bsd/IOKit) | The hardware layer Mac programs ask for. |
| 🪟 | [**WindowServer**](https://github.com/pearOS-bsd/WindowServer) | The screen: windows, mouse, keyboard, animations. |
| ✨ | [**SkyLight**](https://github.com/pearOS-bsd/SkyLight) | The “language” apps use to ask the screen for a window. |
| 🎞️ | [**QuartzCore**](https://github.com/pearOS-bsd/QuartzCore) | Animations and layers. |
| 🔮 | [**Solarium**](https://github.com/pearOS-bsd/Solarium) | Liquid Glass, the macOS 26 material (in progress; used by the window server). |
| 🎨 | [**CoreUI**](https://github.com/pearOS-bsd/CoreUI) | Reads the Mac’s image catalogs (buttons, symbols). |
| 🧩 | [**AppKit**](https://github.com/pearOS-bsd/AppKit) | The toolbox for buttons, menus and text — our own, written back class by class. Where it is not enough, the real AppKit from your Mac is used. |
| 🚀 | [**open**](https://github.com/pearOS-bsd/open) | `open SomeApp.app` — starts a Mac app on pearOS. |
| 🧰 | [**SDK**](https://github.com/pearOS-bsd/SDK) · [**LaunchServices**](https://github.com/pearOS-bsd/LaunchServices) · [**IconServices**](https://github.com/pearOS-bsd/IconServices) | Compatibility pieces; app launching, icons and file types. |
| 🔤 | [**UIFoundation**](https://github.com/pearOS-bsd/UIFoundation) · [**HIToolbox**](https://github.com/pearOS-bsd/HIToolbox) · [**SwiftUI**](https://github.com/pearOS-bsd/SwiftUI) | Text system, menus and events, and notes and tests for running the real SwiftUI. |
| 🏛️ | [**libsystem**](https://github.com/pearOS-bsd/libsystem) · [**libdispatch**](https://github.com/pearOS-bsd/libdispatch) · [**libobjc**](https://github.com/pearOS-bsd/libobjc) · [**libcxx**](https://github.com/pearOS-bsd/libcxx) · [**libxpc**](https://github.com/pearOS-bsd/libxpc) · [**swift-runtime**](https://github.com/pearOS-bsd/swift-runtime) · [**thirdparty**](https://github.com/pearOS-bsd/thirdparty) | The runtime layer. Mostly upstream sources with their licences, so far; at run time the libraries still come from your Mac. |
| 🧱 | [**CoreFoundation**](https://github.com/pearOS-bsd/CoreFoundation) · [**Foundation**](https://github.com/pearOS-bsd/Foundation) · [**CoreGraphics**](https://github.com/pearOS-bsd/CoreGraphics) · [**CoreText**](https://github.com/pearOS-bsd/CoreText) · [**ImageIO**](https://github.com/pearOS-bsd/ImageIO) · [**Security**](https://github.com/pearOS-bsd/Security) · [**SystemConfiguration**](https://github.com/pearOS-bsd/SystemConfiguration) · [**CFNetwork**](https://github.com/pearOS-bsd/CFNetwork) · [**CoreServices**](https://github.com/pearOS-bsd/CoreServices) | Core frameworks, being rebuilt step by step (early; most are still Apple's, from your Mac). |
| 🛰️ | [**CoreWLAN**](https://github.com/pearOS-bsd/CoreWLAN) · [**IOBluetooth**](https://github.com/pearOS-bsd/IOBluetooth) · [**CoreAudio**](https://github.com/pearOS-bsd/CoreAudio) · [**IOSurface**](https://github.com/pearOS-bsd/IOSurface) · [**IOPS**](https://github.com/pearOS-bsd/IOPS) · [**DisplayServices**](https://github.com/pearOS-bsd/DisplayServices) · [**DoNotDisturb**](https://github.com/pearOS-bsd/DoNotDisturb) | Hardware and system frameworks (Wi‑Fi works in part; the others are planned). |
| ⚙️ | [**d**](https://github.com/pearOS-bsd/d) | Services that run quietly in the background. |
| 🖥️ | [**apps**](https://github.com/pearOS-bsd/apps) | Dock, Cocoa Finder, menu bar, Control Center, Spotlight, Notification Center, login window, Terminal, TextEdit. |
| 🧪 | [**tests**](https://github.com/pearOS-bsd/tests) | Runs real Mac apps and checks them (the Finder end-to-end tests are in `apps`). |
| 💿 | [**iso**](https://github.com/pearOS-bsd/iso) | Builds the bootable disk image (USB / VM). There is no installer yet. |
| 🥾 | [**ploader**](https://github.com/pearOS-bsd/ploader) | The boot screen. |
| 📦 | [**pkgbuild**](https://github.com/pearOS-bsd/pkgbuild) · [**package-repo**](https://github.com/pearOS-bsd/package-repo) | Where software packages come from. |
| 🛍️ | [**AppStore-Backend**](https://github.com/pearOS-bsd/AppStore-Backend) | The server behind the App Store. |
| 🎮 | [**virtio**](https://github.com/pearOS-bsd/virtio) · [**clevo_wmi**](https://github.com/pearOS-bsd/clevo_wmi) | Drivers (virtual graphics, Clevo keyboard lights). |
| 🔣 | [**glyphs**](https://github.com/pearOS-bsd/glyphs) | Our own symbol catalogue and pictures. **GPL-3.0**, shipped only as data. |
| 🌋 | [**Metal**](https://github.com/pearOS-bsd/Metal) · [**metal2vulkan**](https://github.com/pearOS-bsd/metal2vulkan) | Metal over Vulkan (experimental, off by default). metal2vulkan is a separate **GPL** helper program. |
| 📚 | [**docs**](https://github.com/pearOS-bsd/docs) · [**research**](https://github.com/pearOS-bsd/research) · [**codemap**](https://github.com/pearOS-bsd/codemap) | Documentation; notes and experiments; a map of the code. |

The rest (`ploader`, `kext`, `AirDrop`, `dynldr`, ...) are small helpers and forks; each repository says what it is.

---

## Featured

<p align="center">
  <a href="https://github.com/pearOS-bsd/darwinator"><img src="https://github-readme-stats.vercel.app/api/pin/?username=pearOS-bsd&repo=darwinator&theme=tokyonight&hide_border=true" alt="darwinator"></a>
  <a href="https://github.com/pearOS-bsd/WindowServer"><img src="https://github-readme-stats.vercel.app/api/pin/?username=pearOS-bsd&repo=WindowServer&theme=tokyonight&hide_border=true" alt="WindowServer"></a>
</p>
<p align="center">
  <a href="https://github.com/pearOS-bsd/AppKit"><img src="https://github-readme-stats.vercel.app/api/pin/?username=pearOS-bsd&repo=AppKit&theme=tokyonight&hide_border=true" alt="AppKit"></a>
  <a href="https://github.com/pearOS-bsd/d"><img src="https://github-readme-stats.vercel.app/api/pin/?username=pearOS-bsd&repo=d&theme=tokyonight&hide_border=true" alt="d"></a>
</p>

---

## The project in numbers

<p align="center">
  <img src="https://raw.githubusercontent.com/pearOS-bsd/.github/main/profile/stats/numbers.svg" alt="pearOS in numbers" width="440">
  <img src="https://raw.githubusercontent.com/pearOS-bsd/.github/main/profile/stats/languages.svg" alt="Languages of the pearOS BSD project" width="440">
</p>

<p align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=alxb421&theme=tokyonight&hide_border=true&ring=30d158&fire=ff9f0a&currStreakLabel=30d158" alt="Streak">
</p>

### Growth

<p align="center">
  <a href="https://star-history.com/#pearOS-bsd/darwinator&pearOS-bsd/WindowServer&pearOS-bsd/AppKit&Date">
    <img src="https://api.star-history.com/svg?repos=pearOS-bsd/darwinator,pearOS-bsd/WindowServer,pearOS-bsd/AppKit&type=Date&theme=dark" width="70%" alt="Star history">
  </a>
</p>

### Made by

<p align="center">
  <a href="https://github.com/pearOS-bsd/misc/graphs/contributors"><img src="https://contrib.rocks/image?repo=pearOS-bsd/darwinator" alt="Contributors"></a>
</p>

---

## Want to help?

1. ⭐ **Star** the repositories you like — it really helps.
2. 🐛 **Try it** in a virtual machine and tell us what breaks (open an *Issue*).
3. 🛠️ **Pick a small task** — every repo has a README that says how to build it.

<div align="center">

**Source code: BSD-2-Clause** (glyphs and metal2vulkan: GPL, kept apart). No Apple files are in any repository.

**Made with ❤️ for people who like Macs, BSD, and understanding how things work.**

</div>
