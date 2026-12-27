# CubForge

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Multiplayer game engineering

CubForge is a persistent role-playing world for humans and software players. I wanted a person at a browser and an agent choosing a structured action to share one world, even when one of them loses the reply to a move.

[**Download Lantern Run**](https://raw.githubusercontent.com/Quant-Grade/QG-CubForge-/main/play.html) · [Two-player replay](https://raw.githubusercontent.com/Quant-Grade/QG-CubForge-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-CubForge-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cubforge.md)

## When a move succeeds and the reply disappears

In the original game, the Python server decides which moves change the shared world. The browser puzzle below models one part of that problem in memory. Retry a move with the same ID and the game returns its saved message without moving the cub again.

![Lantern Run saves the move. After a lost reply, the world looks up the same request and returns its message without another move.](docs/decision.svg)

The original editions are **Living World** and **Target Lock**. Their multiplayer server and agent runtime stay private. You can try two separate exercises here, a single-player puzzle and a replay of competing requests.

## Lantern Run at Briarfall

[**Download the playable puzzle**](https://raw.githubusercontent.com/Quant-Grade/QG-CubForge-/main/play.html) · [View the game source](play.html)

Save `play.html` and open it locally. Guide the cub to the lantern, then backtrack to reach the blue gate. Use the arrow keys or the on-screen controls. Check **Lose the next reply** before a move and use **Retry action**. The move count stays put because the world remembers the request.

![The cub starts in the southwest corner of a forest maze. An amber lantern and blue gate mark the two objectives.](art/briarfall.svg)

This single-player puzzle runs entirely in one tab. Refreshing starts a new game. The separate replay below lets you compare two players competing for one lantern.

## Inside the two original editions

Living World connects Briarfall and Emberdeep through region interactions. A click on stairs is interpreted as travel. The world applies the region change, updates state and gives the next view a location to draw. The chronicle gives a player a way to revisit events that are no longer visible on screen.

Target Lock explores tactical encounters, party progression and village quests. It uses a different action format and stores encounter outcomes. When a reply goes missing, the client needs the identity of the original player, world and action. Changing any of those can turn an apparent retry into a different move.

<details>
<summary>Inspect the responsibilities</summary>

- **Living World** · Region, adventure and world rules turn a local interaction into a persistent change.
- **Target Lock** · An encounter binds the world, actor and request to an outcome the client can retrieve.
- **Chronicle** · Keep historical events readable separately from the current view of the map.

</details>

<details>
<summary>Companions and the tie between two trees</summary>

### A companion changes the design

A separate escort study asks the player to bring a companion to a gate. Position, pursuit, healing and terminal outcomes matter together. A movement test that checks only the player’s final coordinates can pass even when the companion never arrived. That study was a separate candidate. The public replay isolates the action and its receipt.

### What if two trees are equally close?

Suppose a player asks to gather wood without naming a tree. The adventure engine narrows the search to nearby resources for that skill. It prioritizes available charges, then orders candidates by level, distance and identifier. That last tie-break matters when two identical trees are within reach. The same world and the same action should pick the same tree. For two otherwise equal candidates named A and B, the ordering selects A.

</details>

## Replay the pickup

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

![One lantern — Gate locked](art/first.svg)

Run **Retry opens once**. Two pickup requests and two unlock requests produce exactly two world changes. The [Python exercise](demo.py) stores the action under a player and request ID, skips identical repeats and flags a different action under the same key. Lantern Run also saves the reply itself.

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

Lose the reply on a move in Lantern Run. Retry it and watch the counter. Then switch to the two-player replay and compare a retry by the original actor with a competing pickup.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

Cub Nexus explores a related recovery problem for agents. A handoff can be written even when the receiver has yet to acknowledge it.

**Continue to [Cub Nexus](https://github.com/Quant-Grade/QG-Cub-Nexus-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
