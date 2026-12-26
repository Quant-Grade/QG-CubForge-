# CubForge

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Persistent multiplayer human and AI RPG

A player takes a lantern from a chest. The world saves the action, but the reply disappears. What happens when the player clicks again?

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-CubForge-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-CubForge-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cubforge.md)

![One lantern — Gate locked](art/first.svg)

## Lantern Run at Briarfall

[**Download the playable puzzle**](https://raw.githubusercontent.com/Quant-Grade/QG-CubForge-/main/play.html) · [View the game source](play.html)

Save `play.html` and open it locally. Guide the cub to the lantern, then backtrack to reach the blue gate. Use the arrow keys or the on-screen controls. Check **Lose the next reply** before a move and use **Retry action**. The move count stays put because the world remembers the request.

![The cub starts in the southwest corner of a forest maze. An amber lantern and blue gate mark the two objectives.](art/briarfall.svg)

This single-player puzzle runs entirely in one tab. Refreshing starts a new game. The separate replay below lets you compare two players competing for one lantern.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Start with a single pickup, then replay the same request. Compare the number of requests with the number of world changes. A different action with the same identifier must never inherit the first response.

![Retry opens once — Gate open](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| One lantern | Gate locked |
| Retry opens once | Gate open |
| Changed request | Request conflict |
| Second player | Gate locked |
| Scout first | Gate open |
| No lantern | Gate locked |

The browser game and Python exercise are small local demonstrations. The game keeps one session in memory. The Python model replays supplied actions without a network or model backend.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "actions": [
    [
      "Cub",
      "1",
      "take"
    ]
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## A shared world has to remember what happened

CubForge uses a browser as the human player’s window into a persistent world. Software players interact through structured actions. That creates a game design problem with a systems consequence. A slow response should leave the player uncertain about the reply, never accidentally perform a second move.

## Two editions, two kinds of interaction

Living World connects Briarfall and Emberdeep through region interactions. A click on stairs is interpreted as travel. The world applies the region change, updates state and gives the next view a location to draw. The chronicle gives a player a way to revisit events that are no longer visible on screen.

Target Lock explores tactical encounters, party progression and village quests. It uses a different action format and stores encounter outcomes. When a reply goes missing, the client needs the identity of the original player, world and action. Changing any of those can turn an apparent retry into a different move.

| Component | What to check |
| --- | --- |
| **Living World** | Region, adventure and world rules turn a local interaction into a persistent change. |
| **Target Lock** | An encounter binds the world, actor and request to an outcome the client can retrieve. |
| **Chronicle** | Keep historical events readable separately from the current view of the map. |

## A companion changes the design

A separate escort study asks the player to bring a companion to a gate. Position, pursuit, healing and terminal outcomes matter together. A movement test that checks only the player’s final coordinates can pass even when the companion never arrived. That study was a separate candidate. The door example below isolates only action replay.

## Three players arrive at Briarfall

Suppose a player asks to gather wood without naming a tree. The adventure engine narrows the search to nearby resources for that skill. It prioritizes available charges, then orders candidates by level, distance and identifier. That last tie-break matters when two identical trees are within reach. The same world and the same action should pick the same tree. In the illustrated example, A sorts before B.
