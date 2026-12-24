# Bus messages
<!-- agent-hint
covers: the messagebus topics of the skill and their data
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: pictures.md
-->

This page lists the messages that connect the skill to a wallpaper manager and a home screen. It is for developers of such components.

In the tables, `<skill_id>` is `skill-ovos-wallpapers.openvoiceos`.

## Sent

<!-- table: sent -->
| Topic | Data | When |
| :--- | :--- | :--- |
| `ovos.wallpaper.manager.register.provider` | `provider_name`, `provider_display_name` | The skill starts. |
| `<skill_id>.get.wallpaper.collection` | none | The skill starts. The skill receives this message itself. |
| `ovos.wallpaper.manager.collect.collection.response` | `provider_name`, `wallpaper_collection` | The answer to `<skill_id>.get.wallpaper.collection`. |
| `ovos.wallpaper.manager.set.wallpaper` | `provider_name`, `url` | A wallpaper request, or the answer to `<skill_id>.get.new.wallpaper`. |
| `homescreen.wallpaper.set` | `url` | A wallpaper request. |

`url` is the path of the downloaded file. `wallpaper_collection` is the list of these paths. In the answer to `<skill_id>.get.new.wallpaper`, `url` is `null` when the search gets no picture.

## Received

<!-- table: received -->
| Topic | What the skill does |
| :--- | :--- |
| `<skill_id>.get.wallpaper.collection` | Gets random pictures and answers with the list. |
| `<skill_id>.get.new.wallpaper` | Gets random pictures and answers with the first one. |

Both requests replace the list that "next picture" and "previous picture" use, when the search finds pictures.

## The wallpaper manager

The [wallpaper manager plugin](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-wallpaper-manager) asks a provider for its collection after the registration. It also owns the automatic wallpaper rotation. See its documentation for the messages that select a provider and start the rotation.

The skill sends its registration only when it starts. It does not listen for `ovos.wallpaper.manager.loaded`. A manager that starts after the skill does not get the registration. In that case, restart the skills service while the manager runs.

---
[← Prev](pictures.md) · [Home](index.md)
