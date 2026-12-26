# Changes in this fork

Based on upstream v0.1.4. Tested on x86-64 Omarchy (Intel and NVIDIA graphics) with an iPhone 18 Pro Max on iOS 27.3, over USB and Wi-Fi.

## Fixes

- **Viewer closes at launch on NVIDIA** (`mirror.py`): MPV and NVIDIA's Vulkan driver both claim the Wayland color surface, so Hyprland disconnects MPV. `--target-colorspace-hint=no` leaves it to the driver.
- **Typing stops input** (`connection.py`): iOS 27.3 aborts its input service when a request that wants a reply has an even message id. Requests now use odd ids, as in pymobiledevice3 11.24.0. The pinned 11.13.1 stays, because 11.24.0 removed functions that `connection.py` imports.

## Interface

- **Optional toolbar** (`orientation.py`, `usb_input.py`): `{"toolbar": false}` in `~/.config/iphone-mirror/ui.json` hides the Home and Search buttons. Restart the mirror after a change.
- **Swipe up for Home** (`edge_gesture.py`, `usb_input.py`): drag up from the bottom 4% of the picture to go Home. Holding for the app switcher is not reliable yet. The swipe is sent as a CoreDevice digitizer event marked as starting at the bottom edge, because iOS ignores plain touches for system gestures. A click there is still a tap. In landscape, the drag presses the Home button instead.
- **Startup spinner** (`spinner.py`, `mirror.py`, `cli.py`): replaces the progress text. Errors and Retry stay as text.
- **Window identity**: the app ID is `iphone-mirror` instead of `mpv`.
- **Launcher icon**: the desktop entry uses the icon name `iphonemirror`. The artwork is not in this repository. Install your own as `~/.local/share/icons/hicolor/256x256/apps/iphonemirror.png`.

## Hyprland setup

In `~/.config/hypr/hyprland.lua`:

```lua
o.window({ class = "^iphone-mirror$" }, {
  float = true,
  center = true,
  rounding = 48,
  tag = "-default-opacity",
  opacity = "1 1",
})
if hl.plugin and hl.plugin.hyprbars then
  hl.window_rule({ match = { class = "^iphone-mirror$" }, ["hyprbars:no_bar"] = true })
end
```

In `~/.config/hypr/bindings.lua`:

```lua
o.bind("SUPER + ALT + I", "iPhone mirror", "iphone-mirror start --connection auto")
```

## Developer image on newer iPhones

`setup-phone.sh prepare-image` cannot load an image for iPhone models that Apple's per-model image does not list, such as the iPhone 18 Pro Max. With the phone connected by USB, trusted, unlocked, and in Developer Mode, a newer pymobiledevice3 can install the generic image:

```sh
python3 -m venv ~/.local/share/iphone-mirror-tools/venv
~/.local/share/iphone-mirror-tools/venv/bin/pip install pymobiledevice3==11.84.0
~/.local/share/iphone-mirror-tools/venv/bin/python -m pymobiledevice3 mounter auto-mount
```

If `setup-phone.sh pair-wifi` fails, the same tool can pair: `python -m pymobiledevice3 lockdown remotepairing --pair`.
