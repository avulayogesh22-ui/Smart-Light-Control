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

[light.c](src/light.c) isolates the decision logic so you can test it without a board. This educational example runs on a computer and does not include hardware drivers or the original board firmware.

```sh
gcc -std=c11 -DTEST src/light.c -o check
./check
```

The program exits silently when all assertions pass. Hardware behavior requires separate validation.

## Next iteration

Separate auto/manual states, add PWM dimming and calibration, and resolve shared pin assignments.

[View the project on my portfolio](https://avula-yogesh.dearpause16.chatgpt.site/projects/light) · Avula Yogesh
