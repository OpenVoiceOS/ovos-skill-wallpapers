# Wallpaper Changer
<!-- agent-hint
covers: what the skill does, how to install it, what to say and the answers
source: __init__.py, locale/en-US/, pyproject.toml, settingsmeta.json
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill gets pictures from [wallhaven.cc](https://wallhaven.cc). Ask by voice, and it shows a picture or sends it out as your new wallpaper.

## Install

Run this command in the environment that runs OpenVoiceOS:

```bash
uv pip install --prerelease=allow ovos-skill-wallpapers
```

The command allows prereleases because PyPI has the 2.x releases of this skill only as prereleases. These pages describe 2.x. The skill needs `ovos-workshop` 9.6.0a1 or later. The stable release 2.1.1 of `ovos-core` does not accept that version. The `ovos-core` releases from the prerelease 2.2.4a1 accept it. Restart OpenVoiceOS after the install. The skill id is `skill-ovos-wallpapers.openvoiceos`.

The skill needs:

- Internet access to `wallhaven.cc`.
- A screen, to show pictures.
- For the desktop wallpaper, the [wallpaper manager plugin](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-wallpaper-manager). The skill sends each new wallpaper on the messagebus. The plugin applies it to the desktop. The [home screen skill](https://github.com/OpenVoiceOS/ovos-skill-homescreen) also listens for it.

## What to say

<!-- table: examples -->
| You say | Result | It answers |
| :--- | :--- | :--- |
| "new wallpaper" | Sets a random wallpaper. | "ok, searching for pictures", then "enjoy your new wallpaper" |
| "change wallpaper to nature" | Sets a wallpaper from a search for "nature". | "Searching for images with nature", then "enjoy your new wallpaper" |
| "show me a picture" | Shows a random picture. | "ok, searching for pictures" |
| "show me a picture with dogs" | Shows a picture from a search for "dogs". | "Searching pictures about dogs" |
| "next picture" | Shows the next picture. | A short sound. |
| "set this as the wallpaper" | Sets the picture on the screen as the wallpaper. | "enjoy your new wallpaper" |

Where a dialog file gives more than one answer, the skill picks one at random. By default, "next picture" and "set this as the wallpaper" work for 2 minutes after a picture or wallpaper request, see [Voice commands](docs/voice-commands.md).

Sentences in other languages include "muda o fundo de ecrã" (pt-PT), "change le fond d'écran" (fr-FR) and "verander mijn achtergrond" (nl-NL).

## Settings

The skill reads no setting. The file `settingsmeta.json` lists fields for a settings interface, but the skill code reads none of them. A change to those fields has no effect.

## Documentation

The [documentation index](docs/index.md) gives the reading order.

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | Each intent, its sentences, the topic words and the languages. |
| [Pictures](docs/pictures.md) | Where the pictures come from, where they go and what happens on an error. |
| [Bus messages](docs/bus-messages.md) | The messages that the skill sends and receives. |
| [Home screen, OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/homescreen/) | How OpenVoiceOS shows a home screen on a device with a display. |

## Credits

JarbasAi.

## License

[Apache-2.0](LICENSE)
