# Rulla

![Rulla](icon.png)

Rulla makes the screen of a car with an IHU 3.0 head unit (Volvo Sensus) a screen for films that an Android phone sends. IHU is Volvo's short name for the head unit. It is for people who want to watch a film from the phone in a parked car. It needs the phone app [Rulla for Android](https://github.com/emilwojcik93/rulla-android).

> [!WARNING]
> This is an experiment. It is not from Volvo, Google, YouTube, Jellyfin or any other company. It is made for an IHU 3.0 only. Unofficial software can damage the head unit. Use it at your own risk.
> The driver must not use it while the car moves. A picture that the driver can see is dangerous, and in many countries it is against the law.

## What it does

- Holds up to 2 s of the film in the car, so that a short gap of the link is not seen.
- Draws the controls of the film: play and pause, 10 s back, 30 s forward, previous, next, slider, chapters, subtitles, speed, like.
- Uses the buttons of the car and of the steering wheel for play, pause, next and previous.
- Shows the film also in the small window.
- Takes the picture away when the car moves, and when the reversing camera comes. The phone settings `driving` and `sound_moving` change what happens while the car moves. `driving` is for a passenger.

## What you need

- A car with an IHU 3.0 and [Homebrew](https://github.com/aaayd/SPAppstore).
- An Android phone with [Rulla for Android](https://github.com/emilwojcik93/rulla-android).
- A USB cable with USB tethering, or the hotspot of the phone. The phone listens on TCP port 47810.

The phone app: install [Obtainium](https://github.com/ImranR98/Obtainium), tap **Add app**, enter `https://github.com/emilwojcik93/rulla-android`, then tap **Install**. To remove it: Android **Settings**, **Apps**, **Rulla**, **Uninstall**.

## Install

In Homebrew: **Repositories**, **Add repository**, type `emilwojcik93/rulla`. Then install Rulla on the **Apps** tab.

Without a network in the car: download `Rulla_v<version>.vbf` from a [release](https://github.com/emilwojcik93/rulla/releases). Copy it into a folder `apps` on a FAT32 USB stick. Do not put it into the root of the stick: the software download of the head unit itself reads `.vbf` files there. In Homebrew, press **Repositories**, **Install from USB**.

## Use

1. Park the car.
2. Connect the phone with a USB cable and switch on USB tethering. Or connect the car to the hotspot of the phone.
3. Open the app on the phone.
4. Open Rulla in the car. It finds the phone by itself. The first time, allow the car in the phone.
5. Choose a film on the phone.

> [!CAUTION]
> Some cars do not report their speed. Rulla then asks **Is the car parked?** The answer **Yes** counts until the car closes the app. The picture does **not** go away when the car drives. Before you drive, leave Rulla with the home button. To make Rulla ask again, open another app, then open Rulla again. Homebrew and Android Auto+ do not count.

A tap on the screen shows the controls. A second tap, or 5 s without a touch, hides them.

You can install NordJar and Rulla together. Each has its own phone app.

## Take it off

In Homebrew: **Apps**, **Manage**, **Remove**. The logs stay in the shared log folder of the head unit, `\HDD3\homebrew\logs\Rulla\`.

## Limits

- We test the picture and the controls with stand-ins on a computer. We did not try everything in a car. See [CHANGELOG.md](CHANGELOG.md).
- A large picture shows at most about 30 times a second.
- Nothing can be drawn over the picture.
- The link to the phone has no encryption. Use the USB cable or a network that you control.
- A release with the mark "pre-release" is an automatic build that nobody tried in a car. To get these builds, add `emilwojcik93/rulla@beta` in Homebrew.

## Source and licence

The source is [emilwojcik93/nordjar](https://github.com/emilwojcik93/nordjar), at the tag in [nordjar.version](nordjar.version). This repository builds it with `build.py --films`. The package is under GPL-3.0, see [LICENSE](LICENSE) and [THIRD-PARTY.md](THIRD-PARTY.md). The README of `nordjar` describes the logs and their id; the folder is `Rulla`.
