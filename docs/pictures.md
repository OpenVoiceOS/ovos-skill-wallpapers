# Pictures
<!-- agent-hint
covers: the search request, the download folder, the screen and error behavior
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: bus-messages.md
-->

This page tells you where the pictures come from and what the skill does with them.

## The search

The skill sends a `GET` request to `https://wallhaven.cc/api/v1/search`. It sends no API key.

<!-- table: search -->
| Parameter | Value |
| :--- | :--- |
| `sorting` | `random` |
| `categories` | `100` |
| `q` | Your topic. The skill sends it only for a request with a topic. |

The words of your topic go to wallhaven.cc. The search request has a limit of 10 seconds for the connection and for each wait for data.

## The download

The skill takes the first 5 results and downloads each picture. It saves them in the `wallpapers` folder of `XDG_DATA_HOME`. The default folder is `~/.local/share/wallpapers`. The file name is the last part of the picture address. The skill does not delete files from the folder. The [wallpaper manager plugin](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-wallpaper-manager) uses the same folder.

The skill gets pictures at these times:

- When it starts.
- On each request for a random picture or wallpaper, and on each request with a topic.
- On a request from the wallpaper manager, see [Bus messages](bus-messages.md).

"next picture", "previous picture" and "set this as the wallpaper" use the pictures that the skill already has.

## The screen

The skill shows a picture with `self.gui.show_image`. You see it only on a device that has a screen and GUI software. [Screens on OVOS](https://openvoiceos.github.io/beta-technical-manual/gui-status/) tells you the state of that software.

## Errors

After a voice request, the skill says that there are no more pictures in these cases:

- The search request fails or returns an HTTP error status.
- The answer is not valid JSON or has no `data` field.
- The search finds nothing.

The skill also searches when it starts and on a wallpaper manager request. When such a search gets no picture, the skill says nothing.

The picture list from the request before stays in place.

The skill does not catch an error in a picture download. The download has no time limit, and the skill does not check its HTTP status.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](bus-messages.md)
