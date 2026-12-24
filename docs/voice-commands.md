# Voice commands
<!-- agent-hint
covers: intents, context gate, topic slot, spoken answers and languages
source: __init__.py, locale/
generated: no
verify: python3 docs/check_examples.py
see: pictures.md
-->

This page tells you what to say and what the skill does with it.

## Example

1. Say "show me a picture with mountains". The skill searches for "mountains" and shows the first picture.
2. Say "next picture". The skill shows the second picture.
3. Say "set this as the wallpaper". The skill sends that picture out as the wallpaper and releases the screen.

## Intents

<!-- table: intents -->
| Intent file | en-US sentence | Needs context | What the skill does |
| :--- | :--- | :--- | :--- |
| `wallpaper_random.intent` | "change my wallpaper" | no | Gets random pictures and sets the first one as the wallpaper. |
| `picture_random.intent` | "show me a picture" | no | Gets random pictures and shows the first one. |
| `wallpaper_about.intent` | "set the wallpaper to space" | no | Searches for the topic and sets the first picture as the wallpaper. |
| `picture_about.intent` | "show me a picture of cats" | no | Searches for the topic and shows the first picture. |
| `next_picture.intent` | "next picture" | `SlideShow` | Shows the next picture. |
| `previous_picture.intent` | "previous picture" | `SlideShow` | Shows the previous picture. |
| `make_wallpaper.intent` | "set this as the wallpaper" | `SlideShow` | Sets the picture on the screen as the wallpaper. |

The full set of sentence patterns is in [`locale/`](../locale/).

## The SlideShow context

The skill sets the context `SlideShow` in your session after a request that gets a picture. The last three intents need this context. From prerelease 3.0.0a1, ovos-core refuses a match of these intents from any intent engine when the context is absent.

By default, the context expires 2 minutes after that request. The key `context.timeout` in `mycroft.conf` sets this time in minutes. The three intents that need the context do not extend it.

At the last picture, "next picture" says that there are no more pictures and stays on that picture. At the first picture, "previous picture" does the same.

## The topic

In the two "about" intents, the words in the place of `{query}` become the search topic. The topic can be at the end of the sentence, as in "show me a picture of cats". It can also be inside the sentence, as in "i want a space wallpaper". Some words point at something and name no topic. The en-US list of these words is:

<!-- table: blacklist -->
| Word or phrase |
| :--- |
| it |
| that |
| this |
| that one |
| this one |
| the same |
| another |
| a new |
| new |
| different |

When the whole topic is one of these, the skill treats the request as a random one. For example, "set the wallpaper to that" sets a random wallpaper. The comparison ignores case, accents and punctuation. Each language has its own `query.blacklist` file.

## Spoken answers

<!-- table: dialogs -->
| Dialog file | en-US answers | When |
| :--- | :--- | :--- |
| `searching_random.dialog` | "ok, searching for pictures", "ok, searching for images" | Before a random search. |
| `searching.dialog` | "Searching for images with {query}", "Searching pictures about {query}" | Before a topic search. |
| `wallpaper_changed.dialog` | "enjoy your new wallpaper" | After the skill sends out a wallpaper. |
| `no_more_pictures.dialog` | "I don't have anymore pictures", "I'm out of pictures to show you" | A search gets no picture, or the list has no further picture. |

Where a row has two answers, the skill picks one at random.

## Languages

Each row shows one sentence from the locale files of that language.

<!-- table: languages -->
| Language | Change the wallpaper | Show a picture |
| :--- | :--- | :--- |
| pt-PT | muda o fundo de ecrã | mostra-me uma imagem |
| pt-BR | mude o papel de parede | me mostre uma imagem |
| es-CO | cambia el fondo de pantalla | muéstrame una foto nueva |
| fr-FR | change le fond d'écran | montre-moi une photo |
| it-IT | cambia il mio sfondo | fammi vedere un'altra foto |
| de-DE | wechsle das hintergrundbild | zeige mir ein Bild |
| nl-NL | verander mijn achtergrond | zoek me een andere foto |
| da-DK | skift mit tapet | vis mig et billede |
| kab | ajdid agilal | sken-iyi-d tugna |
| hi-IN | not supported | not supported |
| bn-IN | not supported | not supported |
| mwr | not supported | not supported |
| ca-ES | canvia el fons de pantalla | mostra una foto |
| en-US | change my wallpaper | show me a picture |
| es-ES | cambia el fondo de pantalla | muéstrame una foto nueva |
| eu-ES | aldatu horma-papera | erakutsi niri argazki bat |
| fa-IR | تغییر کاغذ دیواری | نمایش عکس |
| gl-ES | cambiar o fondo de escritorio | móstrame unha foto aleatoria |
| pl-PL | zmień tapetę | pokaż mi zdjęcie |
| ru-RU | изменить обои | покажи мне фото |
| sv-SE | byt min bakgrundsbild | visa mig en bild |

---
[Home](index.md) · [Next →](pictures.md)
