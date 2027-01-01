<div align="center">

# ZenlessZoneZero-OneDragon — English

Automation for Zenless Zone Zero on Windows, with the program and the game client in English.

![platform](https://img.shields.io/badge/platform-Windows-blueviolet)

</div>

> This is an **unofficial English fork** of [OneDragon-Anything/ZenlessZoneZero-OneDragon](https://github.com/OneDragon-Anything/ZenlessZoneZero-OneDragon). All the credit for the tool goes to its authors. Please report problems with the English version here, not to them.

## Features

- **Auto battle**: custom logic, skill markers, conditions and variables
- **Dodge assistant**: sound and image recognition
- **Daily routines**: video store, scratch card, café, materials, rewards and more
- **Hollow runs**: recognition, events and pathfinding
- **More**: scheduled start, multiple accounts, auto dialog

## Status

The translation is still being tested.

- The program interface and most of the log are in English.
- The launcher's own console messages, some third-party plugins and some squad names are still in Chinese.
- Recognizing the **English game** is tested on only a few tasks. Other screens may still expect Chinese text and stop. Please [send a report](#reporting-a-problem) when that happens.

## Requirements

- Windows 10 or 11
- Zenless Zone Zero for PC, with the game text in English
- A 1920×1080 (16:9) game resolution

## Install

There is no separate download for this fork yet. You use the official package and point it at this repository.

1. Open the [official releases page](https://github.com/OneDragon-Anything/ZenlessZoneZero-OneDragon/releases) and, under **Assets**, download the file ending in **`WithRuntime-Full.zip`**.
2. Extract it to a simple folder, for example `D:\OneDragon`. Avoid spaces and special characters in the path.
3. **Before opening the program**, open [`config/repository.yml`](../config/repository.yml) from this fork and click **Download raw file** (the arrow icon at the top right of the file).
4. Copy the downloaded `repository.yml` into the `config` folder of the program and choose **Replace**.
5. Run `OneDragon-RuntimeLauncher.exe`. On start it downloads the English version from this fork. This needs an internet connection.
6. In the program, open **Accounts**, set **Game Path** to your `ZenlessZoneZero.exe` and check that **Game Language** is **English**.

### Already using the official program?

Do steps 3 to 5 with your current folder. Close the program first. Local changes to program files are overwritten by the update.

If you turned automatic code updates off before, turn them on again, or the English version will not be downloaded.

### Going back to the official version

Replace `config/repository.yml` with the [original file](https://github.com/OneDragon-Anything/ZenlessZoneZero-OneDragon/blob/main/config/repository.yml) and restart.

## Updates

The program updates itself from this fork every time it starts. Close and reopen it to get the latest fixes.

## Reporting a problem

Open an issue on this fork, or send to whoever gave you the link:

- the file `.log/log.txt` from the program folder (or the export from the **Feedback** button)
- a screenshot of the game at the moment it stopped

Remove or cover your **UID** and account name before posting.

## Disclaimer

- For learning and personal use only. **Use at your own risk.**
- Automation tools can break the game's terms of service and your account **may be banned**.
- Not affiliated with HoYoverse or with the original OneDragon team. Do not sell this software or use it for paid boosting.
- The logo belongs to [巡夜子 (yokuminto)](https://github.com/yokuminto) and the original developers.
- The original program may send error logs to a remote service. See the [Privacy Policy](PRIVACY.md).

## License

[GPL-3.0](../LICENSE), the same as the original project.
