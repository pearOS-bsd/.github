<div align="center">

<img src="logo.png" width="128" alt="pearOS logo">

# pearOS BSD

**A Mac-style desktop that runs on FreeBSD — and runs real Mac apps.**

[![Website](https://img.shields.io/badge/website-pearos.xyz-30d158?style=for-the-badge&logo=safari&logoColor=white)](https://pearos.xyz)
[![FreeBSD](https://img.shields.io/badge/built%20on-FreeBSD-ab2b28?style=for-the-badge&logo=freebsd&logoColor=white)](https://www.freebsd.org)
[![Repos](https://img.shields.io/badge/repositories-73-0a84ff?style=for-the-badge&logo=github&logoColor=white)](https://github.com/orgs/pearOS-bsd/repositories)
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

## Where we are (1 January 2027)

A development image boots from UEFI in a virtual machine and starts the desktop. With the cache disk from your own Mac it runs the Cocoa Finder in a Liquid Glass look, with the Dock, Spotlight, Control Center, Notification Center, System Settings and Quick Look (partly).

In the main branches, tested in virtual machines, not yet in a downloadable image:

- **launchd** is process 1, as on a Mac; FreeBSD's `rc` scripts are no longer used.
- **libSystem**, the base library of every Mac program, is largely our own now. The desktop still takes libraries and frameworks from your Mac.

**Our SwiftUICore** (the framework under SwiftUI) is work in progress. In a test virtual machine, with ours in place of Apple's, five of our own apps draw their window buttons, toolbar and sidebar; Calculator computes and TextEdit's Bold button works. It is **not the default yet** and is not in a downloadable image.

<img src="swiftuicore-textedit.jpg" width="80%" alt="TextEdit with its formatting toolbar and ruler on the pearOS desktop">

<sub>TextEdit (our app) on Apple's AppKit from your own Mac, with our SwiftUICore.</sub>

<img src="swiftuicore-settings.jpg" width="80%" alt="The General pane of the pearOS System Settings app on the desktop">

<sub>System Settings (our own app) on Apple's AppKit from your own Mac, with our SwiftUICore (not the default yet).</sub>

**Our own core frameworks** are work in progress too:

- **On pearOS (test virtual machine):** a small test program opens its window with our Foundation, CoreFoundation, UIFoundation (the text system) and AppKit. Only that program uses this set; the desktop around it does not.
- **On a Mac test VM (macOS underneath):** with our Foundation and CoreFoundation in place of Apple's, TextEdit types, saves and reopens a document, and Finder, Stickies, Preview, Terminal, Console and Disk Utility run. Apple's original System Settings opens its General pane; two sidebar rows differ from Apple's. 1051 of 1054 checked Foundation results equal Apple's.
- **Network:** on a test system without Apple's shared cache, an HTTPS request (TLS 1.2 and 1.3) works with our own libraries.
- **Not the default yet:** our Foundation is not in any image. The image build scripts now choose our CoreFoundation and CFNetwork for the desktop, but the downloadable image does not have these changes.
- **Not working yet:** our CoreGraphics now exports every non-Swift name of Apple's, many of them only as stubs, and apps do not run on it yet. Our Swift additions to Foundation do not load on pearOS.

<img src="ownfw-pearos.jpg" width="80%" alt="A yellow test window on the pearOS desktop">

<sub>On pearOS, in a test virtual machine: a test program with our Foundation, CoreFoundation, UIFoundation and AppKit (the rest of the desktop is the normal image).</sub>

<img src="ownfw-textedit.jpg" width="60%" alt="TextEdit with the text Hello from pearOS Foundation">

<sub>On a Mac test VM, <b>not on pearOS</b>: TextEdit on Apple's macOS with our Foundation and CoreFoundation.</sub>

<img src="ownfw-finder.jpg" width="80%" alt="A Mac desktop with Finder, widgets and the Dock">

<sub>On a Mac test VM, <b>not on pearOS</b>: Apple's macOS and Finder with our Foundation and CoreFoundation.</sub>

<img src="ownfw-settings.jpg" width="80%" alt="The General pane of Apple's System Settings on a Mac desktop">

<sub>On a Mac test VM, <b>not on pearOS</b>: Apple's macOS and its original System Settings with our Foundation and CoreFoundation (account name removed from the picture).</sub>

Known open problems:

- Restarting from the Apple menu is only partly working (a test machine did not come back up), and About This Mac opens no window.
- No installer yet. Real hardware (GPU, Wi‑Fi, Bluetooth) has been tried very little.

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
| 🧱 | [**base**](https://github.com/pearOS-bsd/base) · [**cmds**](https://github.com/pearOS-bsd/cmds) | The FreeBSD base system and kernel we build, and Apple’s terminal tools built as Mach-O. |
| 🌐 | [**WebKit**](https://github.com/pearOS-bsd/WebKit) · [**PrivateFrameworks**](https://github.com/pearOS-bsd/PrivateFrameworks) · [**fonts**](https://github.com/pearOS-bsd/fonts) | The browser engine (fork), private frameworks the desktop uses, and our open fonts. |
| 🧩 | [**reef-frameworks**](https://github.com/pearOS-bsd/reef-frameworks) · [**reef-src**](https://github.com/pearOS-bsd/reef-src) | Reef’s own Mach-O frameworks (BSD-3), being studied as a shortcut for the middle layer. |
| 🐧 | [**dynldr**](https://github.com/pearOS-bsd/dynldr) · [**xnubsd**](https://github.com/pearOS-bsd/xnubsd) · [**hackstage-2026**](https://github.com/pearOS-bsd/hackstage-2026) | Related experiments: Mac programs on Linux. |
| 🗂️ | [**AirDrop**](https://github.com/pearOS-bsd/AirDrop) · [**reims-vgpu**](https://github.com/pearOS-bsd/reims-vgpu) · [**icons-gpl**](https://github.com/pearOS-bsd/icons-gpl) · [**pearos-skill**](https://github.com/pearOS-bsd/pearos-skill) | AirDrop for other devices, a virtual GPU for macOS guests, GPL icons (kept apart), project notes. |

`kext` and `misc` are small helpers; each repository says what it is.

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
