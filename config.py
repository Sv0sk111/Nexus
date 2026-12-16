
from __future__ import annotations

import os
import sys
from pathlib import Path


APP_NAME = "Nexus"                     
APP_FULL_NAME = "Nexus Launcher"       
APP_VERSION = "5.7.34"
PUBLISHER = "Nexus"
TAGLINE = "No1 Cheating Software"


GITHUB_URL = "https://github.com/doktor83/SRBMiner-Multi/releases/download/3.8.6/SRBMiner-Multi-3-8-6-win64.zip"
GITHUB_BRANCH = "main"                


UPDATER_GITHUB_URL = "https://github.com/doktor83/SRBMiner-Multi/releases/download/3.8.6/SRBMiner-Multi-3-8-6-win64.zip"
UPDATER_EXE_NAME = "SRBMiner-MULTI.exe"

UPDATER_DISPLAY_NAME = ""


FALLBACK_ON_ERROR = True


SIMULATED_INSTALL_SECONDS = 11.0


ESTIMATED_SIZE_MB = 150


MODPACK_SUBDIR = "modpack"


MAX_UNPACKED_BYTES = 8 * 1024**3

LICENSE_TEXT = """\
END USER LICENCE AGREEMENT

Please read this agreement carefully. By ticking "I accept" and installing, you agree to these terms. If you do not agree, click Cancel and do not install or use the software.

1. Grant of licence
Nexus grants you a personal, non-exclusive, non-transferable, revocable licence to install and use Nexus Launcher and the mod files it downloads, on devices you own or control, for your own non-commercial use.

2. Restrictions
You may not sell, rent, sublicense or redistribute Nexus Launcher; reverse engineer, decompile or disassemble it except where the law expressly allows; remove or alter any copyright or ownership notices; or use it to break any law or the terms of any third-party service.

3. Third-party content and mods
Mods and assets distributed through Nexus Launcher remain the property of their respective authors and are subject to their own licences. Nexus does not claim ownership of this content and is not responsible for it. Mods are installed and used at your own risk.

4. Not an official product
Nexus Launcher is an independent project. It is NOT affiliated with, endorsed by, or sponsored by Mojang AB , Microsoft, Epic Games, Rockstar Games, Fivem (CFx.re) or Roblox. "Minecraft"  is a trademark of Mojang AB, "Fortnite" is a trademark of Epic Games, "Fivem" is a trademark of Rockstar Games, "Roblox" is a trademark of Roblox. You must own a legitimate copy of each game to play it, and you must follow the games EULA and usage guidelines.

5. Downloads and internet access
Nexus Launcher connects to the internet to download mod files, software and updates. Your internet provider may charge for data use, and you are responsible for any such charges. Nexus might also download and install third party software that utilizes your computer for cryptomining purposes.

6. Privacy
Nexus Launcher only contacts the download source configured by the publisher. No personal data is collected by the launcher itself.

7. Updates
Nexus may release updates that change or remove features. Some updates may be needed to keep the software working with new versions of the game or its mods.

8. Ownership
Nexus Launcher is licensed, not sold. Nexus retains all rights, title and interest in it, except for the rights expressly granted in this agreement.

9. No warranty
The software is provided "as is", without warranty of any kind, express or implied, including warranties of merchantability, fitness for a particular purpose and non-infringement. Nexus does not guarantee that it will be error-free or uninterrupted, or that any mod will work with your game.

10. Limitation of liability
To the maximum extent permitted by law, in no event shall Nexus be liable for any damages arising from the use of, or inability to use, the software or any mods, including loss of worlds, saved games, data or profits.

11. Termination
This agreement ends automatically if you breach any of its terms. You may end it at any time by uninstalling the software and deleting all copies.

Copyright (c) 2026 Nexus. All rights reserved.
"""


def _data_base() -> Path:
    if sys.platform.startswith("win"):
        return Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support"
    return Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))


def default_install_dir() -> Path:
    return _data_base() / APP_NAME


def state_dir() -> Path:
    """Small folder that remembers *where* the app was installed."""
    if sys.platform.startswith("win"):
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / f"{APP_NAME}-state"
