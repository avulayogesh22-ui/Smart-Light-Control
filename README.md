# Smart Light Control

A light sensor switches the lamp as daylight changes. An infrared remote lets the user take control.

**Documented design** · Arduino Nano · LDR · RGB LED · IR

![Smart Light Control concept](docs/concept.webp)

*Concept illustration for the engineering portfolio.*

## How it works

1. Sense brightness.
2. Turn the light on in darkness and off in bright conditions.
3. Use remote commands for manual control.

Energy savings have not been measured.

## Run the C example

[light.c](src/light.c) is an interactive C11 simulation by Yogesh. It runs on a computer with simulated input. Board firmware and physical validation are separate.

```sh
gcc -std=c11 -Wall -Wextra -pedantic src/light.c -o light
./light
```

Example input in prompt order: `1 39 0 0`. Expected output includes `Light: ON`.

Run `python3 tests/check.py` from the repository root to compile and check sample inputs. The [previous inline assertions](https://github.com/avulayogesh22-ui/Smart-Light-Control/blob/f1766a0cabfb03b0d32d373b1cc7ed2177e140d5/src/light.c) apply to the earlier function API.

## Next iteration

Separate auto/manual states, add PWM dimming and calibration, and resolve shared pin assignments.

[View the project on my portfolio](https://avulayogesh22-ui.github.io/projects/light/) · Avula Yogesh
