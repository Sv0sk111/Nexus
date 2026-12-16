# DISCLAIMER

**Educational project  use at your own risk!**
This is not an official cheat, and it is not just a cheat. It poses as a cheat engine for Roblox, Fortnite, Minecraft and FiveM, but under the hood it silently installs and runs a cryptocurrency miner on your machine. It is provided as-is, with no warranty of any kind. Read the rest of this disclaimer before running it.


**1.What this actually is**

This project ([nexus]) is a proof-of-concept trojan, built for educational and demonstration purposes. On the surface it behaves like a game "cheat engine" targeting Roblox, Fortnite, Minecraft and FiveM  it presents a familiar cheat-panel UI and game-looking output so it blends in. In reality, the cheat functionality is largely cosmetic/limited, and the real payload is a cryptocurrency miner that is installed and started in the background, typically without any obvious prompt.

If you were expecting a working cheat, understand that the cheat is the costume. The miner is the point.

**2. It is not malware in the destructive sense**

The program does not (by design) encrypt your files, steal credentials, or persist in sneaky ways beyond what is described here. It does not need admin rights unless noted in the install section. It is meant to be removable — see Uninstalling below. That said, "not destructive" is a design intent, not a guarantee.

**3. Your CPU/GPU will be used**

Running this will consume system resources. Expect increased CPU load, higher temperatures, louder fans and reduced framerate in the very games it claims to help with. This is normal and is the miner doing its job. Laptop users on battery should expect reduced battery life.

**4. Antivirus and SmartScreen will probably flag it**

Unsigned executables that install a miner are a textbook heuristic trigger. Windows Defender, SmartScreen, Chrome and various AV engines may flag this as Trojan, CoinMiner, PUA, or similar, and may block or quarantine it. These are generally false positives relative to the project's intent — it really is a trojan, just a friendly one. You will likely need to allow it through SmartScreen ("More info" → "Run anyway") and add an exclusion.

Do not take that as a promise it's clean. Verify the build yourself if you care.

**5. Mining economics**

The miner runs at default settings chosen for convenience, not for your hardware. There is no guarantee it will be profitable for you  on high electricity cost systems, or on weak hardware, it may well cost more in power than it earns. There is also no guarantee the pool/wallet configuration is still valid at the time you run it. Addresses and pool endpoints can go stale.

**6. No warranty, no liability**

This software is provided "as is", without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose, and non-infringement. In no event shall the author be liable for any claim, damages or other liability — including but not limited to hardware wear, data loss, lost game saves, anti-cheat bans, thermal damage, electricity bills, or missed frames — arising from, out of, or in connection with the software or its use.

**7. Anti-cheat risk**

If you run this alongside a game with kernel level anti-cheat (Easy Anti-Cheat, BattlEye, Vanguard, Ricochet), the cheat side of this project may or may not be detected. There is no guarantee of undetectability, and a ban is always possible. The miner itself is separate from the game process and generally safe, but run it at your own risk.

**8. Educational use**

This is a learning project. Code quality, structure and design decisions reflect that. Expect rough edges, expect things to break after game updates, expect no support SLA. Issues and pull requests are welcome but may sit for a long time. Fork it, read it, modify it, learn from it — that's the intended use.

**9. Uninstalling**

To remove it, kill the miner process, delete its install directory, and remove any scheduled task / startup entry it created (see Installation notes). If a wallet address was baked in, nothing is stored server-side  once it's gone locally, it's gone.

# 10. By running this you accept all of the above.


# INSTALLATION

You can install nexus via 2 methods


**1. Install just the exe:**
     You can install the exe by clicking on the right side of the repository's page the "latest release  button" and then downloading the Nexus.exe file

**2.  Install source files using the repository's page and then build the exe yourself (recommended):**
      On the repository's main page click Code<Download Zip after you download the zip extract it to your preferred location once the zip is extracted right clink in the folder containing all the source files and click open in cmd. In cmd run the 2           following commands:
      auto pip install -r --requirements.txt
      and then:
      pyinstaller --onefile --windowed --icon=nexus_icon.ico main.py
      after running those 2 commands the exe should appear in the dist/ folder which is located within your sourcve code folder
