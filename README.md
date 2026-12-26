# iPhone Mirror for Omarchy

See and control your iPhone from your Omarchy desktop, over USB or Wi-Fi.

A fork of [DanielLemky/omarchy-iphone-mirror](https://github.com/DanielLemky/omarchy-iphone-mirror). It fixes a crash with NVIDIA graphics and typing on iOS 27.3, and adds a cleaner window. See [what changed](docs/fork-changes.md).

Tested with an iPhone 18 Pro Max on iOS 27.3 and an Intel + NVIDIA PC.

## Features

- Live iPhone screen over USB, or over Wi-Fi when no cable is connected
- Tap, drag and scroll with your mouse, and type with your keyboard
- Drag up from the bottom to go Home, or drag up and hold for the app switcher
- Paste text from your PC with Ctrl + V
- A window shaped like your phone that turns when the phone does
- Optional Home and Search buttons

## Install

You need Omarchy and an iPhone with a USB cable for the first setup.

```sh
omarchy pkg add python mpv usbmuxd wl-clipboard iproute2
git clone -b ios-27-and-frameless https://github.com/RektyRowdyy/omarchy-iphone-mirror.git
cd omarchy-iphone-mirror
./install.sh
```

The installer then guides you through preparing the phone: trusting this PC, turning on Developer Mode, loading Apple's developer image, and pairing Wi-Fi. It asks before each step. Run `./setup-phone.sh` to repeat it, or follow the [manual steps](docs/phone-setup.md).

If the developer image won't load, which happens on newer iPhones, use [these steps](docs/fork-changes.md#developer-image-on-newer-iphones).

## Use

Open **iPhone Mirror** from the app launcher, or run:

```sh
iphone-mirror start
iphone-mirror stop
```

To hide the Home and Search buttons, put this in `~/.config/iphone-mirror/ui.json` and run `iphone-mirror restart`:

```json
{"toolbar": false}
```

For a window with rounded corners and no title bar, and a keyboard shortcut, add the [Hyprland settings](docs/fork-changes.md#hyprland-setup).

## Update

```sh
iphone-mirror stop
git pull
./install.sh --skip-phone-setup
```

## Remove

```sh
./uninstall.sh
```

This keeps your settings and phone pairing.

## License

[MIT](LICENSE), copyright 2026 Daniel Lemky. The app uses [pymobiledevice3](https://github.com/doronz88/pymobiledevice3), which is licensed under GPL-3.0-or-later. See [third-party notices](THIRD_PARTY_NOTICES.md).
