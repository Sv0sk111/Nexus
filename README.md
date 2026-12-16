# DISCLAIMER

Educational project — use at your own risk!
This is not an official cheat, and it is not affiliated with Roblox, Epic Games, Mojang or Cfx.re. It is a third-party external overlay for Roblox, Fortnite, Minecraft and FiveM. It is provided as-is, with no warranty of any kind. Read the rest of this disclaimer before running it.

1. What this actually is

This project (nexus) is a proof-of-concept external overlay, built for educational and demonstration purposes. It attaches to a supported game process, reads its memory, and renders a cheat panel on top of it — ESP boxes, a skeleton overlay, an aim assist layer, and a set of toggles, all driven from one hotkey-bound menu.

The implementation is deliberately lightweight: an external overlay process, a config file, and per-game signatures. There is no driver, no kernel component, no kernel-mode anti-cheat bypass. If you were expecting a full internal kernel cheat, understand that this sits in the external-overlay tier of the cheat spectrum — cheap, portable, and easy to read.

2. It is not malware in the destructive sense

The program does not encrypt your files, steal credentials, or persist in sneaky ways beyond what is described here. It runs without admin rights; admin is only worth it if the game itself is running elevated and the overlay can't get a handle. It is meant to be removable — see Uninstalling below.

3. Hardware warning

The overlay runs a continuous render loop and reads the target process every frame. Expect measurable overhead: a few FPS gone, higher CPU on the overlay thread, and slightly higher GPU load from the overlay's draw calls. Laptop users on battery should expect reduced battery life. If you are already GPU-bound, drop the overlay's refresh rate or disable skeleton rendering — the panel eats frame time in exactly the game it claims to help with.

4. Antivirus and SmartScreen will probably flag it

Unsigned executables that inject into other processes are a textbook heuristic trigger. Windows Defender, SmartScreen, Chrome and various AV engines may flag this as Trojan, HackTool, PUA or similar, and may block or quarantine it. These are generally false positives relative to the project's intent — every external cheat gets flagged by someone, usually because it is packed or because it opens handles into a foreign process. You will likely need to allow it through SmartScreen ("More info" → "Run anyway") and add an exclusion.

Do not take that as a promise it's clean. Verify the build yourself if you care.

5. Anti-cheat risk

If you run this alongside a game with kernel-level anti-cheat (Easy Anti-Cheat, BattlEye, Vanguard, Ricochet), the overlay may or may not be detected. There is no guarantee of undetectability, and a ban is always possible. External overlays are generally safer than internals, but "generally safer" is not "safe." Test on an account you can afford to lose.

6. Features break on patch days

Signatures and offsets are tied to game builds. When a supported game updates, features stop working — usually all at once, usually without warning. Fixes land when they land.

7. No warranty, no liability

This software is provided "as is", without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose, and non-infringement. In no event shall the author be liable for any claim, damages or other liability — including but not limited to hardware wear, data loss, lost game saves, anti-cheat bans, thermal damage, electricity bills, or missed frames — arising from, out of, or in connection with the software or its use.

8. Uninstalling

To remove it, close the overlay from the tray icon (or kill the process), delete its install directory, and remove any startup shortcut it created. Your config profile lives in that same directory — back it up first if you want to keep your binds and ESP colours. Nothing is stored server-side; once it's gone locally, it's gone.

9. By running this you accept all of the above.
# INSTALLATION

    Click the latest release button on the right side of the repository's page and download Nexus.exe.
    Put it in its own folder — the overlay writes config.ini next to the exe, so don't run it out of Downloads.
    If SmartScreen blocks it, choose More info → Run anyway.
    If antivirus blocks or quarantines it, thats normal, read above number 4.
    Start the game first, get into a match, then launch Nexus.exe.
    Press INSERT to open the panel. END is the panic key and unloads everything.

Requires Windows 10 or 11, 64-bit. Set the game to Borderless Windowed if Fullscreen Exclusive gives you a black overlay. If the panel doesn't appear, run the exe as administrator.
FEATURES

    Player ESP — boxes, names, distance, health and armour bars
    Skeleton / bone overlay
    Aim assist with configurable FOV and smoothing
    Triggerbot
    No recoil / no spread (Fortnite only)
    FOV changer and crosshair overlay
    Stream-proof mode for OBS and other external capture
