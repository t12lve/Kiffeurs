# Kiffeurs: specification

[Français](kiffeurs.md) | English

## Goal

Change Lucia's toe polish, ankle jewel and hand polish, in game, without breaking anything.
The tone is playful and sensual. It is open about loving feet. It stays suggestive, never explicit. Lucia is an adult.

## Scope

- Lucia only, offline story mode. Passers-by will come later.
- A VISE package `packages/kiffeurs` in Luau: the in-game menu works on its own.
- A desktop app "Kiffeurs" (Tauri 2): it drives the mod. It is optional.
- 29 Kiffeurs jewels: 23 toe rings and 6 ankle chains, made in Blender, on the left foot.
- The pictures of the app are photos taken in the game, one for each piece. No drawings.
- A Windows installer (`installeur/Kiffeurs.iss`, Inno Setup 6) and a guide (`guide/`). It puts the mod in each engine that has VISE, and the app with the guide in `%LOCALAPPDATA%\Programs\Kiffeurs`. Kiffeurs does not need ReShade and does not install it.
- Interface and documentation in English and in French.

## Safety rules

1. The mod reads and writes no memory address of the game.
2. It never writes to a save file of the game.
3. It always starts from the outfit worn now. It only changes the slots that were asked for.
4. It keeps the original piece of each slot and can put it back.
5. It never touches the ankle monitor (`71FA0D78`, `843B3916`).
6. It does nothing if the character is not Lucia, or during a fade, a character switch, a fall, a death or in a vehicle.
7. An outfit that does not load is given up after 8 s. Three failures in a row stop the automatic return.

## Channel between the app and the game

- App to game: `%LOCALAPPDATA%\VISE\custom_menu_cmd.json`, written in one go: `{"menu_id":"kiffeurs","k":"seq=12;toe=…;ank=…;hand=…;act=…"}`.
  The mod ignores what is already there when it starts, the `seq` it has seen and unknown values.
- Game to app: the storage of the mod, `scripts\.data\kiffeurs.json`: wanted state, worn state, `ack`, message, heartbeat.

## Acceptance criteria

1. Choosing a polish in the menu puts it on Lucia; "As before" puts the original piece back, identical.
2. Changing the polish does not remove the jewel, and the other way round.
3. With the ankle monitor, the jewel is refused with a message.
4. With Jason, nothing changes; the choice waits for Lucia.
5. After a change of clothes or a load, the choice comes back by itself if the option is on.
6. A game saved with a jewel loads again without Kiffeurs.
7. The app and the menu show the same state.
8. Installing adds a single folder per engine; removing takes it away.

## Assumptions

- Build 1.0.2.1, VISE 1.0.1 or later (packages, ABI 1.1).
- The polishes, manicures and original chains already exist in the game. The mod borrows them from the outfits of other models.
- The 29 jewels are added objects. Their material comes from an object of the game, read with the user's agreement.
- Key to open: `O`, can be changed (`NUM1`, `NUM3`, `SUBTRACT`; zero `F1–F12` conflict with Tequila/VISE/ReShade/mods). Controller: `LB` + down arrow.

## Risks

- New polish colours need a texture read from the game archives. That reading waits for the user's agreement.
- The `stream` folder holds material data taken from the game: not to be published without a second thought.
