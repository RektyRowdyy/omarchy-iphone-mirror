# Development

## Components

```mermaid
flowchart TD
    cli["cli.py<br/>Commands and service control"] --> mirror["mirror.py<br/>Video session, player window, shutdown"]
    mirror --> lifecycle["lifecycle.py<br/>Single instance, status, cleanup"]
    mirror --> connection["connection.py<br/>USB and Wi-Fi connection"]
    mirror --> image["image_preparation.py<br/>Developer image"]
    mirror --> input["usb_input.py<br/>Mouse, keyboard, paste, toolbar"]
    image --> connection
    input --> gesture["edge_gesture.py<br/>Swipe up for Home"]
    input --> orientation["orientation.py<br/>Rotation and window shape"]
    mirror --> spinner["spinner.py<br/>Startup spinner"]
    cli --> spinner
    connection --> phone(["iPhone, through pymobiledevice3"])
    gesture --> phone
    mirror --> mpv(["MPV"])
```

`install.sh` and `uninstall.sh` use `packaging/install_support.py`, which restores the old files if an install fails. A new application file must be added to `APP_FILES` there. `setup-phone.py` is the guided phone setup.

## Run and test

```sh
./setup.sh    # Create .venv and run the tests
./run.sh      # Run from source; close the window to stop
.venv/bin/python -m unittest discover -s tests -v
```

Tests use fake devices and temporary folders, so no phone is needed. They do not prove that a real phone works. Source changes reach the installed app only after `./install.sh`.

## Rules

- On shutdown, release input first and close the phone connection last. Otherwise the phone can stop accepting new sessions.
- Never log clipboard text, keys, pointer positions, passcodes, video, or raw device errors.
- Never commit pairing records or Apple developer images.
