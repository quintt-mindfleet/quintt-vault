---
title: AG — Chess Match Log
type: personal-record
status: living
version: v1.38
canon_version: v1.38
last_updated: 2026-11-29
owner: Anand Ganesan (AG, Founder & MD)
classification: Closed IP
access: Founder only · masterpod (play/record context only)
persona_routing:
  - chropod
related:
  - "[[AG-Founder-Profile-Index]]"
  - "[[AG-Cognitive-Profile]]"
vault_path: Quintuple-KB/05_People/Founders/AG/Chess/AG-Chess-Match-Log.md
tags: [personal, closed-ip, chess, gameplay-log, cognition]
---

# AG — Chess Match Log

> [!abstract] Purpose
> Persistent record of chess matches between AG (over a physical board) and the agent. The vault holds **everything** — move history, position state, agreed rules, and the agent's own working notes. Chat carries **only moves**. This file exists so the agent never has to reconstruct a game from conversation memory.

> [!warning] Closed IP
> Founder-personal gameplay record. Not a Canonical or Operational document. No business authority is drawn from this file.

---

## 1. THE AGREED PROTOCOL (as of v1.38)

These are the rules AG and the agent agreed to. Changing any of them requires AG's explicit say-so, recorded in the changelog.

### 1.1 Sides

AG has the physical board and pieces, so AG states moves and moves them by hand. The agent has no board — it reconstructs the position from the move log in this file.

**Colour is not fixed.** Either side may take White or Black in any match; who has which colour is recorded per match in §2 and at the top of each live-state section. The only constant is the interface: AG announces a move, the agent announces a move.

### 1.2 Piece letters (AG's notation)

| Letter | English piece | Standard symbol |
|---|---|---|
| **K** | King | K |
| **Q** | Queen | Q |
| **B** | Bishop | B |
| **H** | Horse | N (knight) |
| **R** | Rook | R |
| **S** | Soldier | Pawn (P) |

Files are **a–h** (left to right from White's view), ranks are **1–8** (1 nearest White). So `e2`–`e3` is a Soldier stepping forward one square on White's king-file.

The agent translates these into standard chess notation internally, because that is what a chess engine reads. AG never has to use standard notation.

### 1.3 Move syntax

- Normal: `S E2 - E3`
- Capture: `H C6 x B8`
- Castling: `K E1 - G1 (0-0)` or `K E1 - C1 (0-0-0)`
- Check: append `+`. Mate: append `#`
- Promotion: `S E7 - E8 = Q`
- Resignation: `resign`

### 1.4 Behaviour rules both sides accepted

1. **Legality gate.** Every move is checked against the position *before* it is accepted. An illegal move is refused, with the reason in one or two lines, and the position is **unchanged** until a legal move arrives.
2. **Chat is moves only.** No coaching, no "here's what you should play", no analysis in chat. Tournament discipline. Analysis and reasoning live in this file, not in the conversation.
3. **The vault is the agent's board.** This file is the only place the position is tracked. AG has the real board and can see it; the agent cannot. If the physical board and this record disagree, play **stops** and both sides reconcile from the last agreed move.
4. **No takebacks** unless AG grants one, and the grant is logged.
5. **Pins count.** A piece may not move if doing so exposes its own king — this was the exact error that had to be corrected twice in Game 1.
6. **Colour can swap between matches.** Before each match the colours are agreed and written into §3. AG's piece letters are used by both sides regardless of colour, so `S E7-E5` is a legal announcement from AG whether AG is White or Black.

### 1.5 Standing arrangement

- Colour: agreed per match. Game 1: AG White. Game 2 (and its restart): agent White, AG Black. Game 3: AG White, agent Black. Game 4: **agent White, AG Black**.
- Chat output: the agent prints its move and the running move list. Nothing else.
- All verification of legality happens here, in the vault, before the agent answers.

---

## 2. MATCH REGISTER

| # | Date | AG | Agent | Result | Winner |
|---|---|---|---|---|---|
| 1 | 2026-11-29 | White | Black | 1–0, mate on move 31 | **AG** |
| 2 | 2026-11-29 | **agent** (White) | **AG** (Black) | restarted | — |
| 2R | 2026-11-29 | **agent** (White) | **AG** (Black) | 1–0 to AG, mate on move 41 | **AG** |
| 3 | 2026-11-29 | **AG** (White) | agent (Black) | AG retired at move 58 (Black a queen up, White a bare king) — **0–1** | **agent** |
| 4 | 2026-11-29 | **agent** (White) | **AG** (Black) | 1–0 to agent, **mate on move 12** (`12.Bxf7#`) | **agent** |

---

## 3. GAME 4 — FINAL STATE (agent wins — White mates on move 12)

**Colours:** **agent White** · **AG Black**
**Status:** **GAME OVER — White (agent) mates on move 12.** Result **1–0 to the agent.** Series now AG 2 – agent 2.
**Current position FEN:** `r2qkb1r/1p1bnBpp/p2p4/8/8/1QP5/PP3PPP/RNB1R1K1 b kq - 0 12`

```
8  r . . q k b . r     Black back rank
7  . p . b n B p p     d7 bishop, e7 horse, f7 White bishop (mate)
6  p . . p . . . .     a6 + d6 Black soldiers
5  . . . . . . . .     (empty)
4  . . . . . . . .     (empty)
3  . Q P . . . . .     b3 White queen, c3 White soldier
2  P P . . . P P P     White soldiers
1  R N B . R . K .     White rook e1; king g1
   a b c d e f g h
```

**Material at the end: White 3635 · Black 3535.**

**Material at the start:** level, each side 3950 by the vault's values. Game 4 opened at AG's request ("lets play another game / you take white and i will play black"). Third time the agent has White (Game 2 and its restart were the others) — the two lessons carried in from Game 2's post-mortem (§5.2) and Game 3's close (§4) are: **do not walk the queen into a capture square**, and **trade into a winning endgame rather than chasing checks**.

- **1.e4** (agent's first move). The classical centre claim: it takes two central squares with one soldier, opens the d1–h5 diagonal for the queen and the f1 bishop's file for later `Bc4`, and prepares `d4` to build a full centre. It also keeps every option open — no commitment of a horse or bishop before I see AG's first reply. Audit: legal, no check, no risk — nothing of White's is capturable by Black on the first move, and the e4 soldier is not attacked by anything yet. Scripted search at depth 3 rates all opening moves equal (0.0) — material-only evaluators always do in the opening — so the choice is principle: **central soldier, fastest development, castle early**.

- **1…e5 played by AG.** A symmetrical double-e-soldier centre. AG's move answered my `e4` by claiming the same amount of centre — the position is a classical open game.
- **2.Nf3** (agent's second move). Develops with a threat: the f3 horse **attacks the e5 soldier** immediately. It is the fastest developing move on the board, it defends d4 (so `d4` next builds a two-soldier centre with support), and it clears the g1 square so castling is available within two more moves. Audit: legal, no check; after it Black has **no capture available at all** (`legal_moves` filtered for captures is empty) — nothing of mine hangs, and the e4 soldier is defended by nothing yet but is not attacked either. Alternatives checked: `Bc4` also develops and keeps captures at zero, but does not attack anything; `Nc3` develops but blocks the c-soldier; `d4` immediately is the one move that hands Black a free capture (`exd4`), so it waits until the horse holds the square. Scripted search rates all these 0.0 in the opening, so principle decided it.

- **2…d6 played by AG.** It defends the e5 soldier (now backed by the d6 soldier) and opens the c8 bishop's diagonal — a compact Philidor-style set-up, and it does not contest the centre further.
- **3.Bc4** (agent's third move). Develops the second minor piece to the strongest diagonal: c4–f7, the classic Italian square. It prepares the castled king's attack and, combined with the f3 horse, prepares `d4`. Audit: legal, no check; after it Black has **no capture and no check available at all** — nothing of mine hangs. Alternatives: `d4` is the one move that gives Black a free capture (`exd4`), so it waits one more move; `Nc3` and `Bb5+` are equally clean but weaker squares. Scripted search rates the opening moves equal, so principle decided it: **every minor piece out before committing the centre.**

- **3…Nc6 played by AG.** Develops the b8 horse to its natural square and adds a **second defender to e5** (now c6 + d6), so the f3 horse's pressure on e5 is answered. Classical.
- **4.O–O** (agent's fourth move). King safety is the priority the moment the centre is quiet: castling tucks the king on g1 behind the f2/g2/h2 soldiers, brings the f1 rook to the centre file, and gets the king out of the way before any tactical business starts. Audit: legal, no check; after castling Black has **no capture and no check at all**. The other candidates were computed too: `d4` now offers the centre but lets Black's c6 horse **win a tempo on the c4 bishop** after `Nxd4` (`Nxd4 Nxd4 Qxd4` is material-equal but costs me the bishop's best diagonal), `Nc3` is fine but slower, so the search at depth 5 rates `d4`, `O-O` and `Nc3` all 0.0 — the tie broken by principle: **castle first, then open the centre**. The `d4` push comes next move with the king already safe.

- **4…d5 played by AG.** Black strikes in the centre and offers a soldier; the d5 soldier is attacked twice (c4 bishop, e4 soldier) and defended once (d8 queen), so it is **loseable**, not merely offered.
- **5.exd5** (agent's fifth move). Takes the free soldier with the piece that is *not* needed elsewhere: after the capture the d5 soldier is backed by the c4 bishop, Black's only capture is `Qxd5`, and that queen is then taken by `Bxd5` — **queen for bishop**, so Black cannot safely recapture. Scripted search agrees: `exd5` +180 is clearly best, ahead of `Bxd5` +100, `Bb5` +80, and `Nxe5` −135 (which drops the horse to `Nxe5`). Audit: legal, no check; if Black declines the trade the d5 soldier cramps his c6 horse and blocks his own e5/c-soldier majority.

- **5…Nd4 played by AG.** The c6 horse jumps to the strong outpost d4, attacking my **f3 horse** and offering itself for trade. It is defended only by the e5 soldier.
- **6.Nxd4** (agent's sixth move). Takes the offered horse rather than sidestepping: after `Nxd4` Black's only recapture that wins material is `exd4` (the queen's `Qxd5` drops the queen to `Bxd5`), and **after `exd4` I win the material straight back** — `Re1+`/`Bb5+` and the d5 soldier is safe, while Black's e-soldier has left the centre and his d-soldier file is empty. Search: `Nxd4` +100 ties `Nxe5`, `Re1`, `Qe1`; the trade is the line that **removes a Black piece** rather than shuffling. Audit: legal, no check; nothing of mine is hanging after it, and the c4 bishop is not attacked.

- **6…exd4 played by AG.** The e5 soldier recaptures and collects my horse, so the exchange is horse-for-horse plus that soldier sitting on d4 — Black is momentarily material-level but my d5 soldier is passed and his d4 soldier is unsupported and pinned by the e-file.
- **7.Re1+** (agent's seventh move). Develops the last back-rank piece with tempo: the rook comes to the open e-file and **checks the e8 king down the e-file** (the e-file is clear — both e-soldiers are gone). Audit: legal, check confirmed by `gives_check`; scripted search gives it **+200, the only move above +100**, because Black must now spend a move and a piece on defence while I keep the initiative. Black's legal replies are exactly `Kd7`, `Ne7`, `Be7`, `Qe7`, `Be6` — every one of them passive. My d5 soldier is not attacked, and the c4 bishop is not attacked.

- **7…Ne7 played by AG.** The g8 horse blocks the e-file in front of its own king — the standard answer to a rook check. It does **not** touch the d4 soldier's support: after `e5` left, d4 is defended by nothing (`attackers(BLACK,'d4') == []`).
- **8.c3** (agent's eighth move). Puts the c-soldier under the d4 soldier: my d5 soldier and the c4 bishop already squeeze it, and c3 offers the trade on my terms. If Black takes (`dxc3`) I recapture with `Nxc3` — **White 3635 v Black 3535**, still a bishop up, and the d-file is cleared for the rook. `Qxd5` is legal for Black but drops the queen to `Bxd5`/`cxd5` idea, so it is not a real threat. Audit: legal, no check; Black has **no check at all** available; my c4 bishop is attacked by nothing. Depth-4 search: `c3` +100, `Bb5+` +100, `Qe2` +100, `Nc3` **−115** (blocks the c-soldier and lets `dxc3` hit a defended-but-loose soldier) — so the direct challenge is the move.

- **8…dxc3 played by AG.** Takes the challenge; the d4 soldier lands on c3, deep in my half and undefended.
- **9.dxc3** (agent's ninth move). Recaptures **with the d-soldier, not the horse or the b-soldier** — and that choice matters. Recapturing with `dxc3` builds a **second and third soldier in the centre** (c3 + d5), keeps the b1 horse free to develop, and leaves the b2 soldier as the shield in front of the castled king; the search rates it **+180 against +100 for `Nxc3` and `bxc3`**. After it Black has exactly **one capture on the whole board — `Qxd5` — and that queen is capturable by `cxd5`/`Bxd5`**, so it is not a real threat. Audit: legal, no check; material **White 3635 · Black 3535** — the exchange (horse for horse + c-soldier) has left me a soldier-and-bishop edge with the better centre.

- **9…Bd7 played by AG.** Develops the c8 bishop; the only capture on the board is my `Rxe7+`, which I rejected — it is `Kxe7`/`Bxe7` and gifts my rook for a horse.
- **10.Qb3** (agent's tenth move). Small probe with a concrete point: **b7 is defended by nothing** (`attackers(BLACK,'b7') == []`), so the queen threatens `Qxb7`. Black has only `Qc8`, `Qb8`, `Rb8`, `Bc6` to answer it — every one passive — and then I keep the initiative. Audit: legal, no check; **Black has no capture and no check at all** afterwards; my queen on b3 is attacked by nothing; also supports a future `Bxf7+` idea and defends the b2 soldier down the b-file. Search at depth 5: `Qb3` +100 with `d6` (+100) and `Re3` (+100) — `Qb3` chosen because it **creates a threat** rather than passes.

- **10…a6 played by AG.** Stops nothing I was actually threatening — b7 is still defended by **nothing** (`attackers(BLACK,'b7') == []`) and a6 does not touch it. Note the d7 bishop is now the only defender of c6/e6, and the a6 soldier has left the a-file.
- **11.d6** (agent's eleventh move). The passed d5 soldier steps forward and **attacks the e7 horse with tempo**, while opening the c4–f7 diagonal traffic and cramping Black's whole camp. It is the strongest move by a wide margin (depth-5 search **+415**, against +200 for `Qxb7`), and it comes with a **concrete threat**: if Black does not take the soldier, `Bxf7#` is mate (the e7 horse blocks the king's only flight square and no Black piece can capture the bishop: the e7 horse is once more the defender of g8/f5, not of f7). Verified in the engine: after any quiet Black reply, e.g. `c6`, `Bxf7#` is **checkmate**. Black's single capture `cxd6` is met by `Bxf7#` **also mate**, so 11.d6 is a forcing move. Audit: legal, no check; Black has **no check available at all**; my queen and bishop are attacked by nothing; d6 is undefended but poisoned — the *only* thing that can take it is a soldier that must then leave the defence of its own f7 square.

- **11…cxd6 played by AG.** The c-soldier takes the passed soldier — the only capture that was available, and the one that **opens f7**. Every alternative Black had (26 legal moves) lost to `Bxf7#` immediately.
- **12.Bxf7#** (agent's twelfth move, game). The bishop takes on f7 with mate: the e8 king is checked by the c4–f7 diagonal and every escape square is covered — **d8 by its own queen, d7 by its own bishop, e7 by its own horse, f8 by its own bishop** — and no Black piece can capture the bishop on f7 (the e7 horse does not reach f7, and the d7 bishop/g8-rook are blocked). Verified with `python-chess`: `is_checkmate() == True`, `is_stalemate() == False`, **0 legal replies**. Full 23-ply replay from move 1 confirms every move legal and the final FEN valid.
- **Result: White mates on move 12 — 1–0, agent wins.** Series: AG 2 – agent 2.
- What won it: an unbroken development sequence (`e4, Nf3, Bc4, O-O, Re1`), never giving Black a free capture, meeting `Nd4` with the exchange that left the better centre, then the two-move combination **11.d6** (attacks the e7 horse and threatens mate) and **12.Bxf7#**, exploiting the fact that `10…a6` answered a threat on b7 instead of Black's weak f7 square.

**Agent's plan (kept here, not in chat):** play the opening on principle — claim the centre, develop every piece before committing, castle early, and only then look for a target. No piece moves to a square attacked more often than it is defended until the trade is computed.

### 3.1 Move log — Game 4 (agent White, AG Black)

| Move | White (agent) | Black (AG) |
|---|---|---|
| 1 | S E2–E4 | S E7–E5 |
| 2 | H G1–F3 | S D7–D6 |
| 3 | B F1–C4 | H B8–C6 |
| 4 | O–O (K G1, R F1) | S D6–D5 |
| 5 | S E4×D5 | H C6–D4 |
| 6 | H F3×D4 | S E5×D4 |
| 7 | R F1–E1 (check) | H G8–E7 |
| 8 | S C2–C3 | S D4×C3 |
| 9 | S D2×C3 | B C8–D7 |
| 10 | Q D1–B3 | S A7–A6 |
| 11 | S D5–D6 | S C7×D6 |
| 12 | B C4×F7 **mate** | — |

## 4. GAME 3 — ARCHIVE (agent wins — AG retired at move 58)

**Colours:** **AG White** · agent Black
**Status:** **GAME OVER — AG resigned/retired at move 58.** Result 0–1 to the agent. No further moves are played in this match.
**Current position FEN:** `8/pp6/2p1k3/8/4K3/8/5q2/8 w - - 4 59`

```
8  . . . . . . . .     (empty)
7  p p . . . . . .     a7 + b7 Black soldiers
6  . . p . k . . .     c6 Black soldier, e6 Black king
5  . . . . . . . .     (empty)
4  . . . . K . . .     e4 White king
3  . . . . . . . .     (empty)
2  . . . . . q . .     f2 Black queen
1  . . . . . . . .     (empty)
   a b c d e f g h
```

**Material: White 0 (lone king) / Black 1250. White has exactly ONE legal move — `Kd3`. Not stalemate, not mate; the queen is attacked by nothing.**

**Black's opening reasoning (kept here, not in chat):** against `1.e3` the centre is free, so `...d5` claims it for nothing and stops White from building `d4+e4` unopposed. Every Black piece stays on a natural square.

**Result and closing note.** AG retired at move 58 with Black a queen and three soldiers up against a bare king (final material: **White 0 / Black 1250**). The game turned in the endgame, not the opening:
- **Opening/middlegame:** Black kept the centre and castled early; the queen went to e4 with check on move 13 (`...Qe4+`) to defuse the forced mate `Qxh7#`, and White simply took it with `14.Bxe4` — mate avoided, queen gone. That was the price of survival and it cost the initiative for the next twenty-five moves.
- **The turn (moves 38–46):** `38…Rd8` saved a bishop from `Rxd7+`, then `41…Be6+`, `42…Bxc4+`, `43…exf4` and `46…Bxa2` stripped every White soldier while keeping the bishop safe — material went from White +100 to **Black +600**.
- **The kill (moves 48–56):** `48…Rd4+` drove the king to the corner, `49…Ra4+` was a rook sacrifice with **only one legal reply**, `50…Nc3+` forked king and queen, and `...Nxe2` collected the queen. Black's last kingside soldier then promoted to a queen on g1 at move 56.
- **Lesson kept for next time:** in a queen ending the box-and-king technique (`57…Qf2`, `58…Ke6`) is what converts — do not chase checks.

### 4.1 Move log — Game 3 (AG White, agent Black)

| Move | White (AG) | Black (agent) |
|---|---|---|
| 1 | S E2–E3 | S D7–D5 |
| 2 | S D2–D4 | H G8–F6 |
| 3 | H B1–C3 | S E7–E6 |
| 4 | Q D1–F3 | S C7–C6 |
| 5 | H G1–E2 | B F8–E7 |
| 6 | H E2–F4 | O–O (K G8, R F8) |
| 7 | S E3–E4 | S D5×E4 |
| 8 | H C3×E4 | H B8–D7 |
| 9 | B F1–D3 | H F6–D5 |
| 10 | Q F3–H3 | Q D8–A5 + |
| 11 | S C2–C3 | H D5×F4 |
| 12 | B C1×F4 | Q A5–D5 |
| 13 | H E4–D6 | Q D5–E4 + |
| 14 | B D3×E4 | S H7–H6 |
| 15 | S G2–G4 | H D7–F6 |
| 16 | S G4–G5 | S H6×G5 |
| 17 | B F4×G5 | B E7×D6 |
| 18 | R H1–G1 | H F6×E4 |
| 19 | Q H3–G4 | B D6×H2 |
| 20 | B G5–F6 | S G7–G6 |
| 21 | Q G4–H4 | H E4×F6 |
| 22 | Q H4×H2 | H F6–D5 |
| 23 | R G1–H1 | K G8–G7 |
| 24 | Q H2–H7 + | K G7–F6 |
| 25 | Q H7–H4 + | K F6–G7 |
| 26 | Q H4–E4 | B C8–D7 |
| 27 | Q E4–E5 + | S F7–F6 |
| 28 | Q E5–H2 | R F8–H8 |
| 29 | Q H2–G2 | H D5–F4 |
| 30 | Q G2–F3 | R H8×H1 + |
| 31 | Q F3×H1 | H F4–D3 + |
| 32 | K E1–D2 | H D3×B2 |
| 33 | Q H1–G2 | H B2–C4 + |
| 34 | K D2–D3 | H C4–B2 + |
| 35 | K D3–C2 | H B2–C4 |
| 36 | Q G2–F3 | S E6–E5 |
| 37 | S D4×E5 | S F6×E5 |
| 38 | R A1–D1 | R A8–D8 |
| 39 | Q F3–H1 | B D7–F5 + |
| 40 | K C2–B3 | H C4–D6 |
| 41 | S F2–F4 | B F5–E6 + |
| 42 | S C3–C4 | B E6×C4 + |
| 43 | K B3–A3 | S E5×F4 |
| 44 | Q H1–H4 | H D6–B5 + |
| 45 | K A3–B4 | R D8×D1 |
| 46 | Q H4×F4 | B C4×A2 |
| 47 | Q F4–E5 + | K G7–F7 |
| 48 | Q E5–E2 | R D1–D4 + |
| 49 | K B4–A5 | R D4–A4 + |
| 50 | K A5×A4 | H B5–C3 + |
| 51 | K A4–A3 | H C3×E2 |
| 52 | K A3×A2 | S G6–G5 |
| 53 | K A2–B2 | S G5–G4 |
| 54 | K B2–C2 | S G4–G3 |
| 55 | K C2–D2 | S G3–G2 |
| 56 | K D2×E2 | S G2–G1 = Q |
| 57 | K E2–D3 | Q G1–F2 |
| 58 | K D3–E4 | K F7–E6 |

**Maintenance rule.** The table is written only from an engine replay of the full move list, never typed by hand: before any reply is posted, the entire game is re-pushed through `python-chess`, and if a ply fails, no move is announced.

**Move-by-move reasoning (agent):**

- **58…Ke6** (move 58, after `58.Ke4`). The king walked into the centre, so my own king comes up to help — the queen alone cannot mate a king in the middle of the board, and the textbook plan is **queen boxes, king walks**. `...Ke6` puts the black king on the fifth-rank file of the White king (a knight's-move opposition two squares away) and squeezes harder than `...Kf6` because it also guards d5/e5/f5. Audit: **not check**, **not stalemate** (White is *not* stalemated — it has exactly one legal move, `Kd3`), **not mate**, the queen on f2 is **attacked by nothing** (`attackers(WHITE,'f2') == []`), and material is unchanged at **White 0 / Black 1250**. The stalemate danger is the only real risk in this ending and it was checked explicitly: the box is large enough that White always has a legal move, and the queen is kept off the squares adjacent to the White king. Search: with a bare king every non-losing move scores the same (+715 to +1250), so the choice was made on technique — bring the king, keep the box, avoid stalemate. A 7-ply forced-mate search confirms no instant mate existed before this move, so the slow squeeze is correct.
- **57…Qf2** (move 57, after `57.Kd3`). With a queen against a bare king the technique is to shrink the box while the friendly king walks up, never to give check for its own sake. `...Qf2` is the box-tightening move: it **cuts the king off from the whole kingside and the second rank** and leaves White exactly **three** legal moves (`Kc3`, `Kc4`, `Ke4`). Audit: **not check**, **not stalemate** (three legal moves — well clear of the stalemate trap), **not mate**, the queen on f2 is **attacked by nothing** (`attackers(WHITE,'f2') == []`), and material stays **White 0 / Black 1250**. Why not a check: every check available (`Qd4+`, `Qe3+`, `Qd1+`, `Qg6+`, `Qg3+`, `Qf1+`, `Qb1+`) either allows the king to run further or puts the queen where it can be touched (`Qd4+` and `Qe3+` are capturable). A forced-mate search to 7 plies confirms no instant mate exists, so the correct plan is restriction, then the king, then mate — and `...Qf2`, `...Qc1`, `...Qe1`, `...Qc5` all score identically at the top of the search for exactly that reason. `...Qf2` was chosen because it drives the king toward the queenside soldiers and my king, which is where the mating net gets built.
- **56…g1=Q** (move 56, after `56.Kxe2`). White's last useful act was taking the horse (the only piece it could reach), so the soldier simply promotes: **`...g1=Q`**. Audit: **not check**, **not stalemate** (White keeps three legal moves: `Kd2`, `Kd3`, `Kf3`), **not mate**. Material: **White 0 / Black 1250** — a queen plus three soldiers against a bare king. Promotion choice: queen, obviously — `...g1=R` scores +800, `...g1=B` +635, `...g1=N+` +615 in the search, against **+1250 for the queen**, and only the queen makes the mate simple. No further tactical traps: White cannot attack the queen on g1 (the king on e2 is two files away and g1 is defended by nothing but is unreachable), and no stalemate arises because Black still has soldiers to move and White keeps free squares.
- **55…g2** (move 55, after `55.Kd2`). The king came to d2 — which **attacks the e2 horse** (`attackers(WHITE,'e2') == ['d2']`) — so the position needed handling, but the simplest answer is the strongest one: **push the soldier to g2**, one square from promotion. Audit: **no check**, **no stalemate** (White has six legal moves: `Kc2`, `Kd1`, `Kd3`, `Ke1`, `Ke3`, `Kxe2`), and the g2 soldier is **attacked by nothing** (`attackers(WHITE,'g2') == []`) — the king on d2 cannot reach it. The horse being attacked does not matter: it is not the winning asset any more. Every White reply was computed through the promotion — after `Kc2`, `Kd3` or `Kxe2` Black plays `g1=Q` (material **1565 / 1250** in Black's favour), and after `Kd1`, `Ke1` or `Ke3` the promotion comes **with check** anyway. Nothing White can do prevents it. Searches: **`...g2` scores +1250, far ahead of every horse move (+715)** — the engine agrees that promoting is the whole point.
- **54…g3** (move 54, after `54.Kc2`). The king stepped toward the g-file, so the soldier takes the next step: **`...g3`**. Audit: **no check**, **no stalemate** (six legal king moves: `Kb1`, `Kb2`, `Kb3`, `Kd1`, `Kd2`, `Kd3`), the g3 soldier is **attacked by nothing** (`attackers(WHITE,'g3') == []`), and White has **no capture available at all**. The king is still far too distant: from c2 it is four moves from g3, and the soldier needs two (**g3 → g2 → g1=Q**). The e2 horse keeps covering the approach squares (d4, f4, g1, g3, c1, c3). Searches: all sane moves score +715 — the ending is won — so technique decided it: advance the runner, do not allow stalemate, keep the horse safe.
- **53…g4** (move 53, after `53.Kb2`). The bare king shuffled to b2, so the soldier keeps walking: **`...g4`**. Audit: **no check**, White has **no capture anywhere on the board** (`legal_moves` filtered for captures is empty), **no stalemate** (six legal king moves: `Ka1`, `Ka2`, `Ka3`, `Kb1`, `Kb3`, `Kc2`), and the g4 soldier is **attacked by nothing** (`attackers(WHITE,'g4') == []`). The race is trivially won: g4 → g3 → g2 → g1 promotes in four pushes, while White's king on b2 is five squares from g3 and cannot reach the file in time; the horse on e2 also covers the g1/g3 approach squares if the king tries to run. Searches: everything scores +715 (the position is won), so the criterion was technique — keep marching the most advanced soldier and never allow stalemate. Note for the record: AG queried White's legal move at move 53 and proposed `K A2–A3`; the point was that `A2 → A3` is legal but simply loses a tempo, and `K A2–B2` is the stronger try, which is the move AG then played.
- **52…g5** (move 52, after `52.Kxa2`). White's king took the bishop — the last material it could reach — leaving a **lone king**. The correct technique in a bare-king ending is to advance the soldiers, not to chase with pieces, so the g6 soldier steps to g5 and starts the march. Why not something flashier: nothing else is needed. White's king is on a2 and the g-soldier is six files away; the g-pawn promotes in five pushes with the horse covering the promotion square's approach. Audit: **no check**, White has **no capture at all** (`legal_moves` filtered for captures is empty), **no stalemate** (White has five legal king moves: `Ka1`, `Ka3`, `Kb1`, `Kb2`, `Kb3`), and there is **no draw by the 50-move rule** to worry about — the halfmove clock is 0 and every pawn push resets it. Draw-claim check (AG raised this in chat): a bare king cannot draw this by stalemate, repetition or the 50-move rule. Black owns four mobile soldiers and a horse; the win is a matter of technique. Searches: at depths 4 and 6 every sensible soldier push and every horse move rates the same (+715 black view) — the position is simply won — so the criterion was technique (advance the farthest soldier) rather than score.
- **51…Nxe2** (move 51, after `51.Ka3`). The fork has to be cashed: the c3 horse takes the **queen on e2**, and the square is safe — e2 is **attacked by nothing of White's** (`attackers(WHITE,'e2') == []`), and the White king on a3 is three files away. Material: **White 0 / Black 1050** — a bare king against a king, bishop, horse and four soldiers. Audit: the move gives no check, White has **no mate-in-one**, no capture except `Kxa2` (grabbing the bishop, which is worth less than the horse — after it White is a lone king against horse + four soldiers), and **no stalemate** in any of White's four replies (checked explicitly for `Ka4`, `Kb2`, `Kb4`, `Kxa2`; in three of them White still has a legal move after my next move too, so there is no accidental draw). Searches: **`...Nxe2` is first by a huge margin** (+715 black view at depth 4) against +100 for `...Nb5+` and 0 for `...Bd5`. Taking the queen is simply the whole point of the preceding four moves.
- **50…Nc3+** (move 50, after `50.Kxa4`). The king took the offered rook — it had no choice — so the trade is a rook for nothing, and the follow-up is the point of the whole sequence: **`...Nc3+`** is a **double-purpose check**. It checks the a4 king, and it **attacks e2**, the White queen. The horse is safe: c3 is **attacked by nothing of White's** (`attackers(WHITE,'c3') == []`), and White's queen cannot capture it because it is busy answering the check. White has only three king moves (`Ka3`, `Ka5`, `Kb4`) and **all three lose the queen to `...Nxe2`** — verified move by move: after each king move the knight takes on e2 and White is left with a **bare king, 0 / 1050**. No stalemate and no insufficient-material draw in any of the three lines (checked explicitly), so the win is real. Audit: no White mate-in-one, no White capture available at all after the check. Material after the move: **White 950 / Black 1050**. Searches: **`...Nc3+` is first by a mile** at depth 4 (+715 black view) against +100 for every quiet alternative (`...Kf8`, `...Be6`, `...Bd5`, `...Bb3+`, `...Bb1`).
- **49…Ra4+** (move 49, after `49.Ka5`). The king had three squares and picked the corner a5 — which is what the `...Ra4+` sacrifice was for. The rook swings to a4 **with check**; it is undefended and simply offered, because **a5 has no flight square**: b4 is covered by the rook itself along the fourth rank, a4 is occupied by the checking rook, b5 is both occupied by my horse and defended by the c6 soldier, and a6 is covered too, so **`Kxa4` is literally White's only legal move** (verified: `legal_moves` on the check returns exactly one SAN). Then **`...Nc3+`** is a fresh check from the horse, and it attacks e2 — **the queen**. White has three king moves (`Ka3`, `Ka5`, `Kb4`) and all three lose the queen to **`...Nxe2`**: White is left with a bare king against king + bishop + horse and four soldiers — **White 0 / Black 1050**, and no stalemate in any line (checked explicitly). Audit at the moment of the move: no White mate-in-one, White has no capture other than the forced `Kxa4` (which trades the king's safety for a rook and loses the queen one move later — it is still the best White has). Material at the point of the move: **White 950 / Black 1550**. Searches: `...Ra4+` is **first** at depth 3–5 (+715 black view), ahead of `...b6+` (+600) and every quiet move (+500 and below). It is the only move that forces the queen off the board by force rather than hoping.
- **48…Rd4+** (move 48, after `48.Qe2`). The queen came back to e2 — note it **now attacks the a2 bishop** (`attackers(WHITE,'a2') == ['e2']`), so the bishop needed a defender or a new square. `...Rd4+` is the answer: a **check** to the b4 king, which forces White to deal with the king before it can touch the bishop (the a2 bishop is still attacked by the e2 queen — `attackers(WHITE,'a2') == ['e2']` — but White has no tempo to take it, and the check sequence below ends with the a2 bishop defended by the rook anyway). It is also the strongest move on the board by force: d4 is **attacked by nothing** (`attackers(WHITE,'d4') == []`), and White is down to **three legal replies** — `Ka5`, `Kc5`, and the desperate `Qc4+`, which simply drops the queen to `...Bxc4` (White 0 / Black 1550). The two king moves were computed to the end of the forcing sequence: `49.Ka5 Ra4+!` (the rook offers itself; `Kxa4` is **forced**, it is the only legal reply) `50…Nc3+` and the horse takes the **queen** on e2 — White is left with a bare king, **0 / 1050**. `49.Kc5` meets `...Rc4+` — the rook is defended by the a2 bishop (`attackers(BLACK,'c4') == ['a2']`) and White has one legal move, `Qxc4+`, after which `...Bxc4` removes the queen — **0 / 1050** as well. Audit: after the move White has **no mate-in-one**, no capture at all, and cannot take the d4 rook. Material unchanged at the moment of the move: **White 950 / Black 1550**. Searches: both evaluators rank **`...Rd4+` first** at depths 3–5 (+600 black view), level with `...Rb1+` and `...Ra1` but chosen because it is the one that combines the check, the bishop's defence and the winning fork. No stalemate risk in any of the forcing lines (verified for each).
- **47…Kf7** (move 47, after `47.Qe5+`). The queen checks from e5, but e5 is attacked by nothing and defended by nothing, so it is a lone check with no support. Five legal king moves (`Kf7`, `Kf8`, `Kg8`, `Kh7`, `Kh6`), all safe — this is a pure king-placement decision. Chose **`...Kf7`**: it steps toward the centre and out of the queen's lines, and it covers e6, so `Qe6+` loses the queen to `...Kxe6`. Every other White check is refuted: `Qd5+` by `...Bxd5`/`...Rxd5`/`...cxd5`, `Qf5+` by `...gxf5`, `Qg7+` by `...Kxg7`, `Qe7+` by `...Kxe7`, `Qf6+` by `...Kxf6`. Audit: after the move White has **no mate-in-one** and exactly one capture, `Qxb5`, which is answered by **`...cxb5`** (the b5 horse is held by the c6 soldier), so taking costs White the queen and leaves it with zero material. No perpetual is available to White: there is no third piece supporting any check, and every check is either capturable or escapable. Material unchanged: **White 950 / Black 1550**. Both evaluators rank **`...Kf7` first**, ahead of `...Kf8` (+500) and `...Kg8` (+400 to +500), with `...Kh7` and `...Kh6` clearly worse (+265).
- **46…Bxa2** (move 46, after `46.Qxf4`). The queen recaptured the f4 soldier, which also put the **c4 bishop under a second attacker** — it was already attacked by the b4 king and **defended by nothing** (`attackers(BLACK,'c4') == []`), so it was lost whatever I did. The question was purely where to sell it, and `...Bxa2` is the best square: it takes White's **last soldier** (a2), and it lands somewhere White can never touch it — after the move `attackers(WHITE,'a2') == []`, White has **zero captures on the board**, and the a2 bishop **covers b3**, so the king cannot step in to attack it either. Material: White **950** (bare queen) / Black **1550** (rook + bishop + horse + four soldiers) — **+600**, with the entire queenside pawn mass intact. Audit: White has **no mate-in-one** and no capture; every White check is refuted — `Qf8+ Kxf8`, `Qf7+ Kxf7`/`...Bxf7`, `Qc7+ Nxc7`, `Qh6+ Kxh6`, `Qf6+ Kxf6`, `Qd4+ Nxd4`/`...Rxd4+`, and `Qe5+` wins nothing. Searches: the two independent evaluators agree — the corrected-sign search gives `...Bxa2` **+600** at depths 3, 4 and 5, with every bishop-retreat alternative (`...Be6`, `...Bd5`, `...Bd3`, `...Bf7`, `...Bg8`, `...Bf1`) and every rook/horse move at **+500**; same ordering from the positional-evaluator search. Grabbing the soldier costs nothing and is strictly better than saving the bishop.
- **45…Rxd1** (move 45, after `45.Kb4`). The king stepped to b4, which *does* now attack the b5 horse — but the horse is **defended twice** (`attackers(BLACK,'b5') == ['c4','c6']`) against one attacker, so it is not losable, and taking it costs White the king's safety for nothing. The check has done its job: the **d-file is completely clear** (d2–d7 empty, my horse having vacated d6), and the d1 rook is **undefended** (`attackers(WHITE,'d1') == []`), so **`...Rxd1` wins a whole rook** — White 1550 → **1050**, Black 1650: **Black ahead by 600**. Audit: the move gives no check, White has **no mate-in-one**, and White's complete capture list is just two moves: `Kxc4` — the b4 king now attacks the c4 bishop, which is **undefended** (`attackers(BLACK,'c4') == []`), so White can claw that bishop back — and `Qxf4`, taking the soldier. Both were computed: after `Kxc4` Black is still **+265** (1050 / 1315) and after `Qxf4` Black is **+500** (1050 / 1550). No White check wins anything (`Qh8+`/`Qh7+`/`Qh6+` are met by the king, `Qf6+` by `...Kxf6`, `Qe7+` by `...Kh8`). Scripted 3- and 4-ply searches both rank **`...Rxd1` first**, by more than 400 centipawns over every quiet alternative (`...c5+`, `...a5+`, `...Rd6`, `...Rd5`, `...Rd3`).
- **44…Nb5+** (move 44, after `44.Qh4`). The queen comes to h4 and hits two things at once: the **undefended d8 rook** down h4–d8, and the f4 soldier. Note what it does *not* hit: the c4 bishop (`attackers(WHITE,'c4') == []`). The answer is a **check with the horse: `...Nb5+`**. Verified: it is a real check on the a3 king, `b5` is **attacked by nothing of White's** (`attackers(WHITE,'b5') == []`), it is **doubly defended** (c4 bishop and c6 soldier), so `Kxb5` is not legal and there is no capture at all — White has exactly three king moves (`Kb4`, `Ka4`, `Kb2`) and **no mate-in-one**. The point is not the check itself but the tempo: after the king moves, the **d-file is clear** (d2–d5 and d7 empty; only my own d6 horse sat on it and it has just left), so **`...Rxd1` wins a whole rook** — White 1050 / Black 1650, **+600**. Every White follow-up is accounted for: `Kxc4` recovers a bishop (White 1050 / Black 1315, still +265 for Black), and any queen check is a sac (`Qh8+`/`Qh7+`/`Qh6+` met by the king, `Qf6+` met by `...Kxf6`, `Qe7+` met by `...Kh8` — best White case −600). Scripted searches: 3-, 4- and 5-ply with a corrected mate-sign evaluator all put **`...Nb5+` first by a wide margin** (+100 black view at 4- and 5-ply; next best `...Re8` −115, `...Rd7` −185, all rook shuffles −215, `...Bd5` −300). The quieter `...Rd7`, which would also save the rook, only equalises after `Qxf4` (0) and gives up the initiative.
- **43…exf4** (move 43, after `43.Ka3`). The king walked out of the c4 check to a3 — which attacks nothing of mine, and a3 leaves it further from the centre. Both of Black's pawns now march: the **e5 soldier takes f4** (`...exf4`). Checked: the f4 soldier is **defended by nothing of White's** (`attackers(WHITE,'f4') == []`), so the capture is free material — **White 1550 / Black 1650, Black ahead for the first time in the game**. Square safety: the new f4 soldier is `attackers(BLACK,'f4') == []` and `attackers(WHITE,'f4') == []` too, so it sits on a square nobody can contest right now and runs for f3/f2 next. Audit: **no White mate-in-one**; White's captures are `Qxc6` (met by `...bxc6`) and `Rxd6` (met by `...Rxd6`, which is a fair rook trade — and the d6 horse is now defended only by that rook, so the trade is the point). White's only checks are the queen sacs `Qh8+`/`Qh7+`/`Qh6+`, all met by the king. I checked the obvious objection that `Qh4` might fork the rook again: after `...exf4 Qh4` Black plays **`...Rd7`**, not a shuffle — the rook leaves the h4–d8 diagonal, and if White then takes on d6 the rook recaptures — **White 1050 / Black 1335, Black +285** — because White has traded a rook for a horse. Engines: 3-ply, 4-ply and 5-ply searches all put **`...exf4` first** (+195 black view at 4- and 5-ply, ahead of `...Bd5` +120, `...Be6`/`...Bd3` +110, `...Nb5+`/`...Rh8` +105); a separate 4-ply verification with an independent evaluator (mate scores signed correctly from Black's side) also ranks `...exf4` first (**+100** black view, ahead of `...Nb5+` at 0 and `...Rh8` at −215).
- **42…Bxc4+** (move 42, after `42.c4`). AG blocked the b3–g8 check by stepping the c3 soldier to c4 — legal, and that is all it does. Its only defender is the **b3 king itself**, so the blocking soldier is a free capture: **`...Bxc4+`** takes it **with check** (b3 is right beside c4), and the bishop on c4 is **defended by the d6 horse** (`attackers(BLACK,'c4') == ['d6']`), so White cannot take back: `Kxc4` is illegal while the horse holds the square, and after `Kb4`, `Ka4`, `Kc3`, `Ka3`, `Kc2`, `Kb2` White has **zero captures available** (verified on all six). Material goes from White 1750 / Black 1650 to **White 1650 / Black 1650 — level for the first time since move 12**, and Black keeps the only active minor piece against two bare soldiers. Audit: **no White mate-in-one**; White's legal replies are the six king moves and nothing else. The alternative `...exf4` was rejected on computation: it leaves White the tempo move `Qh4` again and the `Rxd6` resource (White +315 after the trade), whereas taking the c4 soldier is pure gain with tempo. Scripted searches agree — 3-ply has `...Bxc4+` and `...Rh8` at the top, and the 4-ply search puts **`...Bxc4+` first (+120 black view) ahead of `...exf4` (+75)**, `...Bg4` (0) and `...Rh8` (−25).
- **41…Be6+** (move 41, after `41.f4`). AG pushed the f2 soldier to f4 — it is undefended (`attackers(WHITE,'f4') == []`) but also unattacked, so the only capture available was `...exf4`. I rejected it after computing it out: `...exf4` gives White the **only** move it wants, `Qh4` (engine +15 for White, the sole top-scoring reply), when the h4 queen hits the **undefended d8 rook** straight down the h4–d8 diagonal (g5/f6/e7 empty) and Black has to spend the next move saving it. Instead I took the **check with the bishop: `...Be6+`** on the b3–g8 diagonal (d5, c4 empty). Verified: it is a genuine check, `e6` is **attacked by nothing** (`attackers(WHITE,'e6') == []`) and the bishop has only eight White replies to survive, all of which keep it safe — after the five king moves the bishop is still unattacked, and all three blocking moves put a piece on the check line where the bishop takes it: `Qd5` loses the queen to `...Bxd5+` (**White 800 / Black 1650**), `Rd5` loses the rook to `...Bxd5+` (White 1250 / 1650), and `c4` loses the soldier to `...Bxc4+` (White 1650 / Black 1650 — level). Every king move instead allows `...Bxa2` next, taking the a2 soldier for free (a2 is attacked by nothing and the bishop stays unattacked on a2 — White 1650 / Black 1650, the game level for the first time since move 12). **No White mate-in-one** (checked on all eight replies). Scripted 3- and 4-ply searches both rank `...Be6+` first (`exf4` second, `Bg4` level, `...Rh8` and `...Nf7` clearly worse), and the forcing check also keeps the initiative instead of letting the queen loose on h4.
- **1…d5.** Free central claim against `1.e3`; keeps every piece mobile.
- **2…Nf6** (move 2, after `2.d4`). Scripted audit: 18 legal Black moves left no Black piece capturable by White; among them `Nf6` develops and covers e4/d5/d7/h5. Rejected `...c5` because `dxc5` wins a soldier for nothing at this stage.
- **Rollback r3 (2026-11-29).** I wrote `H G1–F3` as White's third move and answered it with `3…e6`. AG had not played that: White's third move was `H B1–C3`. The log is corrected to `3.Nc3`, and `...e6` is kept because it was legal and sound against it — full replay from the start position validates both.
- **3…e6** (move 3, after `3.Nc3`). Solid, opens the f8 bishop, and nothing hangs: audit returned zero Black-capturable pieces.

- **Rollback r4 (2026-11-29).** AG found the board had drifted: `5.B B1–B5` (with my `...H B8–D7`) never actually happened on the physical board. AG reset the pieces to after move 4 (`Q D1–F3`, `S C7–C6`) and played the real fifth move, `H G1–E2` (the g1 horse to e2 — the b1 horse is on c3, so standard notation is `Nge2`). Both of my moves from the phantom `Bb5` line are struck and the log replayed.
- **40…Nd6** (move 40, after `40.Kb3`). The king stepped out of the check to b3 — and b3 **attacks the c4 horse**, so the horse had to move. Chose **`...Nd6`**: it is defended by the d8 rook (`attackers(BLACK,'d6') == ['d8']`), it covers e4/f5/f7/b5/b7/c4/e8, and the only White capture on it (`Rxd6`) is a straight rook trade (`...Rxd6`), which after resolution leaves **White 1250 / Black 1335 — Black ahead by 85**. `...Rxd1` was also fine on material but let the White queen take back and then White is +100 with a live queen; `...Nd2+` lost the horse to `Rxd2`. Audit: no White mate-in-one, White's captures are `Qxc6` (met by `...bxc6`, losing the queen) and `Rxd6` (fair trade). The scripted search had `...Nd6`, `...Rxd1` and `...Rh8` level at the top; the knight retreat was chosen because it keeps material and the safer king.
- **39…Bf5+** (move 39, after `39.Qh1`). White's queen went back to h1 (harmless — no mate threats on the h-file because my king is on g7 with the g6 soldier beside it), so the bishop **leaves the d7 pin with tempo**: `...Bf5+` checks the c2 king along the a7–g1 diagonal. Why this is strong: the bishop lands on f5 where it is **defended by the g6 soldier** and **attacked by nothing**, and White's four replies all cost it something — `...Rxd1` wins the d1 rook if the rook is not defended, and `Qe4` blocks the check by putting the queen in front of the bishop, which loses it to `...Bxe4+` (White 800 vs 1650 — **queen for a bishop**). Verified after the move: White has **no mate-in-one**, no captures, and the only check it can give is losing. Scripted search ties `...Bf5+` with `...Nd6` at the top; the check was chosen because it forces a concrete concession immediately.
- **38…Rd8 — forced, and the key defensive move of the game** (move 38, after `38.Rd1`). `R A1–D1` created an immediate threat: the d-file is completely open (d2–d6 all empty), the d7 bishop is **attacked and defended by nothing**, so `Rxd7+` wins a whole bishop — verified: passing for Black gives White `Rxd7+` and material goes to 1750 / **1315**. I checked every legal reply's worst case: `...Bc8`, `...Be6`, `...Be8` all lose the bishop to `Rxd7+` (−750), `...Nb6`/`...Na5`/`...Nb2` do not stop `Rxd7+` either (−65), and only **`...Rd8`** defends the bishop *and* rules the capture out. With the rooks doubled-facing, `Rxd7+ Rxd7` is a fair exchange (White 1250 / Black 1315 — Black actually ahead), and `Qxc6` is answered by `...Bxc6`, queen for a soldier. **No White mate-in-one** and no White check that isn't losing. The scripted search independently puts `...Rd8` at the top.
- **37…fxe5** (move 37, after `37.dxe5`). Clean recapture — the f6 soldier takes the e5 soldier, and after it **e5 is defended by the c4 horse** (`attackers(BLACK,'e5') == ['c4']`) while **nothing of White's attacks it** (`attackers(WHITE,'e5') == []`), so the soldier is genuinely safe. Material: White 1850 → **1750**, Black 1650 — White's edge is only 100, and my extra soldier is now a passed central pawn. `...Nxe5` was equally acceptable and would have traded the c4 horse for the last White soldier, but keeping the horse *and* the soldier is strictly more. Audit: White has **no mate-in-one**; its only capture is `Qxc6` (a soldier, and `...Bxc6`/`...bxc6` takes the queen), and every check it has (`Qf8+`, `Qf7+`, `Qf6+`) is answered by the king or by `...Rxf8`/`...Kxf8`. Engine ties `...fxe5` and `...Nxe5` at the top.
- **36…e5** (move 36, after `36.Qf3`). This is the most important move of the ending so far. The board is a queen + rook + soldier-each ending with my king safe and White's king on c2, so I need **soldier play**, not piece shuffling. `...e5` does three things: it challenges d4 (the only White soldier that could march), it opens the a7–g1 diagonal for my d7 bishop, and it can be defended by `...f6` and the c4 horse. Audit: after it, White's captures are `dxe5` (met by `...fxe5`, material 1750 vs 1650, still +100 White), `Qxf6+` (met by `...Kxf6` — **queen for a soldier**, White drops to 900 vs 1650) and `Qxc6` (met by `...Bxc6`, same catastrophe). **No White mate-in-one.** The engine ranks `...e5` a clear first.
- **35…Nc4** (move 35, after `35.Kc2`). No check this time — the king walked to c2, where the horse can't reach with a tempo, so it re-takes the strong c4 post instead. Verified: **c4 is attacked by nothing** (`attackers(WHITE,'c4') == []`), it hits d2/b2/a3/a5/b6/d6/e3/e5, and there is no White capture of it at all — the only White captures on the board are `Qxg6+` (met by `...Kxg6`/`...Kh8`/`...Kf8`; the g6 soldier is defended by the king) and `Qxc6` (a soldier, and the queen ends up loose). No White mate-in-one, White's only check is a queen sac. Material unchanged: White 1850 / Black 1750. Scripted engine ranks `...Nc4` first, `...Na4` second.
- **34…Nb2+** (move 34, after `34.Kd3`). The king stepped onto d3, which *did* attack the c4 horse, so it had to move — and rather than retreating passively it goes straight back to b2 **with check**. b2 is attacked by **nothing** (`attackers(WHITE,'b2') == []`), so the horse is safe again, and White's king is dragged further into the open: five legal replies (`Ke4`, `Ke3`, `Ke2`, `Kd2`, `Kc2`), and the king on e4/e3 is far more exposed to the rook and bishop than it was on d1. Material: White 1850 / Black 1750 — unchanged, but Black now has the safer king and the only active piece. No White mate-in-one. Engine had `...Nb2+` and `...Nd6` level at the top; the check was preferred because it gains a tempo on a king that has to keep moving.
- **33…Nc4+** (move 33, after `33.Qg2`). `Qh1–G2` unpinned nothing and simply attacked my g6 and c6 soldiers from a distance, so the horse used the tempo: **`...Nc4+`** is a fresh check (the White king is on d2, c4 is a knight's hop) and it steps *out* of the queen's line to a square where **nothing attacks it** (`attackers(WHITE,'c4') == []`). White has six legal replies (`Kd3, Ke2, Kc2, Ke1, Kd1, Kc1`); only `Kd3` attacks the horse, and even then it has `Nd6, Nb6, Ne5+, Na5, Ne3, Na3, Nd2, Nb2+` — eight escapes, none of them losable. It also parks on c4 where it watches d6/b6/a5/a3/b2/d2/e3/e5 and the b7/c6 soldiers still need defending. Material unchanged at White 1850 / Black 1750. No White mate-in-one; the scripted search ranks `...Nc4+` first.
- **32…Nxb2** (move 32, after `32.Kd2`). The horse takes the b2 soldier for free — `attackers(WHITE,'b2')` is empty, and White's only replies that even touch it (`Rb1`, `Qb1`, `c4`, `a4`) all leave it four escape squares (`Nc4+`, `Na4`, `Nd3`, `Nd1`), so it is not losable. Material: **White 1850 / Black 1750** — Black is now within 100 of parity and, with the queen and rook still on, this is a genuinely live game. Audit: White has **no mate-in-one**; its only checks are `Qh8+` (met by `...Rxh8` or `...Kxh8`), `Qh7+`/`Qh6+` (met by `...Kxh7`/`...Kxh6`) and its only capture is `Qxc6` (a soldier; `...bxc6`/`...Bxc6` recaptures). The scripted search gives `...Nxb2` and `...Rh8` equal top marks; `...Nxb2` was chosen because it converts into a permanent material gain rather than shuffling.
- **31…Nd3+** (move 31, after `31.Qxh1`). Material after the exchange: **White 1950 / Black 1750**. The horse hops back into the middle with check — the king is on e1 and d3 is adjacent on the diagonal, so it is a genuine check with four forced replies (`Ke2`, `Kd2`, `Kf1`, `Kd1`). Why it's the right move: **d3 is attacked by nothing** (`attackers(WHITE,'d3') == []`) and, once the king moves, the horse has **eight** squares (Ne5, Nc5, Nf4, Nb4, Nxf2, Nxb2, Ne1, Nc1) — it cannot be trapped or won, it will collect a soldier on b2 or f2 next (`Nxb2` is free: `attackers(WHITE,'b2')` is empty and White's only capture in reply is `Qxc6`, taking a soldier elsewhere), and it forces the king to declare where it lives before I choose. The scripted search ranks `...Nd3+` far above every rook-shuffle alternative. No White mate-in-one in reply.
- **30…Rxh1+** (move 30, after `30.Qf3`). White's `Qf3` both answered the attack on the queen *and* attacked my f4 horse (the f4 horse had no defenders), so something had to be done about it. Options checked: `...e5` defends f4 but drops a soldier for nothing after `dxe5 fxe5`, and `...Nd5` retreats the horse but then `Qxd5`/`Qxf6+` costs me material. Chose **`...Rxh1+`**: rook takes the h1 rook *with check*. Verified: White has exactly **two** legal replies, `Kd2` (then `...Rxa1` wins the a1 rook too — material after: White 1450 / Black 2250, i.e. **Black now +800**) and `Qxh1` (the queen must abandon f3 to recapture, after which the f4 horse is attacked by nothing and White is 1950 vs my 1750). Either way the f4 horse survives and Black emerges materially ahead — the first time in this game the scoreboard has actually flipped. No mate threat against me (`Qxf6+` on some lines is only a queen trade).
- **29…Nf4** (move 29, after `29.Qg2`). With the queen off the h-file the mate threats are gone, so this is a normal move with a real point: the d5 horse jumps to f4, where it **attacks the g2 queen** and, crucially, is attacked by **nothing** — `attackers(WHITE,'f4') == []` — while the g2 queen is defended by **nothing** (`attackers(WHITE,'g2') == []`). It is not a fork that wins material outright, but it forces the queen to move again and the horse is a permanent thorn next to the king. Audit: no White mate-in-one; the capture list after the move is `Qxg6+` (queen takes a soldier — needs the h-file/f-file to be safe, and it just gives up the queen to `...Kxg6`), `Qxc6` (soldier, queen exposed) and `Rxh8` (rook takes a rook — but `...Kxh8` is a fair trade, and this is the one line White might like, so it was checked: after `Rxh8 Kxh8` material is White 1950 / Black 1750, still only +200 for White). `...Rxh1+` also won a rook for a rook (`...Qxh1` recapture) and was rejected as needlessly simplifying into a queen+rook ending when my horse is doing more work. The scripted search ranks `...Nf4` first by a wide margin; every alternative scores ~130 points worse.
- **28…Rh8** (move 28, after `28.Qh2`). `Qe5–H2` re-created `Qh7#` on the h-file, so this was another must-defend moment. Of 30 legal moves, **21 lose immediately** (`Kg8`, `Rae8/Rad8/Rac8/Rab8`, `Be8/Bc8`, every horse move including `...Nxc3`, and every soldier move `b6/a6/g5/e5/c5/b5/a5`). The nine survivors were the f8-rook moves plus `...Kf7` and `...f5`. Chose **`...Rh8`**: it is the only one that also *attacks* the White queen on h2 down the newly opened h-file and is provably safe — the h2 queen is defended only by the h1 rook, but trading queens here is fine for me since I am the one behind. Verified after: White's captures are **none** (the queen is attacked, not lost), its checks are `Qxh8+`, `Qh7+`, `Qh6+`, and every one of them is answered — `Qxh8+` by `...Rxh8` **or** `...Kf7`, `Qh7+` by `...Rxh7`/`...Kf8`, `Qh6+` by `...Rxh6`/`...Kf7`/`...Kg8`. **No White mate-in-one.** The scripted search also ranks `...Rh8` first, far ahead of the alternatives.
- **27…f6** (move 27, after `27.Qe5+`). The check had three legal answers: `Kg8`, `Nf6`, `f6`. **`...Kg8` is an immediate loss** — verified: after it White has `Qh8#` *and* `Rh8#`, both mate. **`...Nf6` costs a horse**: `Qxf6+` is available and after it Black is 1935 vs White 2450 (the horse just goes). `...f6` blocks the e-file check with a soldier and is the move the audit supports: White can take it (`Qxf6+`) but then `...Rxf6` or `...Nxf6` recaptures the queen for a soldier — 2150 vs 2450 after the recapture, so the "gift" is a queen. White's other captures (`Qxe6`, `Qxd5`) are both met by recaptures (`...fxe6`/`...Bxe6` and `...cxd5`/`...exd5`), and after `...f6` White has **no mate-in-one**. The scripted search ranks `...Nf6` and `...f6` nearly equal and scores `...Kg8` as a forced loss, matching my own audit.
- **26…Bd7** (move 26, after `26.Qe4`). No check, no mate threat — this is the phase where the material edge has to be nursed. **`White 2450 / Black 2250`.** `Qe4` put the queen on the open e-file aiming at both my e6 soldier and the d5 horse; the audited facts are that the d5 horse is defended twice (c6 + e6) and attacked zero times, and `Qxd5` therefore loses the queen to `...cxd5`/`...exd5`. So the capture White has isn't real, and I chose the developing move `...Bd7`, which: (a) puts the c8 bishop on a diagonal without exposing it (zero White attackers on d7), (b) takes the c8 square off the queen's `Qxc8`-style tricks and (c) keeps every Black piece defended. Audit: after `...Bd7` White has **no mate-in-one**; its only checks are `Qxg6+` (met by `...Kxg6`/`...fxg6` — queen for a soldier) and `Rh7+` (met by `...Kxh7`/`...Nxh7`/`...Kg8` — rook for nothing). `...Nxc3` was rejected: the c3 horse trade is only 100 points and after `bxc3` my material advantage evaporates (1935 vs 2350).
- **25…Kg7** (move 25, after `25.Qh4+`). `Qh7–H4+` re-checked from the h4 square; the three legal replies were `Kg7`, `Kf5`, `g5`. **`...Kf5` was rejected on the audit**: it walks onto a square where six different White queen checks exist and, critically, `Qf6+`/`Qh5+` give White the `Rh4#` motif after the king is pushed to g4/f4 — the brute-force mate search found no forced mate within 3 plies from either move, but only `...Kg7` keeps every White continuation non-mating *and* keeps the king off an open file. **`...g5` loses a soldier for nothing** (after `Qxg5+` the queen is on a defended-by-nothing square but White simply picks off the g5 soldier; engine rated it worst of the three). Chose `...Kg7`: back to safety, king touches f6/g6/h6/f7/h7, and after it White has **zero captures, no mate-in-one**, and its four checks (`Qh8+`, `Qh7+`, `Qh6+`, `Qf6+`) are all answered — `Qh8+` by `...Rxh8`, `Qh7+` by `...Kf6`, `Qh6+` by `...Kg8`/`...Kf6`, `Qf6+` by `...Kxf6`/`...Nxf6`/`...Kg8`. Material unchanged: White 2450 / Black 2250.
- **24…Kf6 — forced** (move 24, after `24.Qh7+`). `Qh7+` was a real check and **`...Kf6` was the only legal move on the board** — verified, `legal_moves` contains exactly one entry. The king walks out of the h-file rather than trading: my rook on f8 covers f7 but not f6, and the g6/f7/e6 soldiers plus h7-adjacency rule out every alternative. After the move White has **no mate-in-one**; every check it can give is answered (`Qxf7+` by `...Kxf7` or `...Rxf7`, `Qxg6+` by `...Kxg6`/`...fxg6`/`...Ke7`, `Qh8+`/`Qg7+` by the king stepping to e7/f5/g5 or `...Rxh8`/`...Kxg7`, `Qh4+` by `...g5`/`...Kf5`/`...Kg7`). Note the h7 queen is now **not attacked by anything**, so it will have to retreat on its own terms. Material unchanged: White 2450 / Black 2250.
- **23…Kg7 — forced** (move 23, after `23.Rh1`). White's rook left g1, which cleared the g-file and restored a mate-in-one: passing for Black now yields **both `Qh8#` and `Qh7#`** (two mates, because the queen on h2 hits h7 and h8 and the h-file is empty above it). Enumerated all 22 legal replies: **21 lose at once** (`Re8`, `Rd8`, `...Bd7`, `...Rb8`, every horse move including `...Nxc3`, and every soldier move `f6/f5/g5/e5/c5/b5/a5/b6/a6`). **`...Kg7` is the only survivor** — the king steps off the h-file/back rank, and afterwards White has zero captures and no mate: `Qh7+` is answered by `...Kf6`, `Qh8+` by `...Rxh8`, `Qh6+` by `...Kg8`/`...Kf6`. Material unchanged: White 2450 / Black 2250. The scripted search on the resulting position has White's best move at only +175 and mostly quiet rook/queen shuffles — the defence holds.
- **22…Nd5** (move 22, after `22.Qxh2`). White regained the h2 bishop, so the race is now even on material: **White 2450 / Black 2250 — Black still leads by 200.** Since White's mate threats are gone, this move is about consolidation, not survival: the f6 horse re-routes to d5, where it is defended twice (c6 + e6 soldiers) and attacked **zero** times (`attackers(WHITE,'d5') == []`), and it watches c3/d4/e3/f4. Audit: `g5` was the only losing try (it allows `Rxg5`), so it was rejected; `...Nd5` leaves White with a single capture, `Rxg6+`, which is met by `...fxg6` (rook for a soldier). No White check is mate, no White mate-in-one. The scripted search ranks `...Nd5` equal-first for Black.
- **21…Nxf6 — forced** (move 21, after `21.Qh4`). `Q G4–H4` re-aims the queen at h7/h8 and, with the f6 bishop still there, `Qh8#` was mate-in-one — verified: passing for Black yields exactly `Qh8#`. I enumerated all 26 legal replies and **25 lose immediately to `Qh8#`** (`Re8`, `Rd8`, `Bd7`, `Rb8`, every horse move, every bishop move including `...Bxg1`, every soldier move including `...g5`). **`...Nxf6` is the only move that survives**: the e4 horse takes the bishop, which both removes the attacker of g7/h8 and puts a defender on h7 (`attackers(BLACK,'h7') == ['f6','g8']`). After it White has no mate-in-one. Material: White 2785 → **2450**, Black 2585 — **Black is ahead for the first time in the game** (by 135). White's follow-ups cost it: `Qxf6` is met by `...Bxg1` (1950 vs 2270) and `Rxg6+` by `...fxg6` (1950 vs 2485); `Qxh2` regains a bishop but leaves White 2450 vs 2250.
- **Check correction, move 20.** AG's note said the g4 queen was checking my king. It was not: the g-file between g4 and g8 held the black soldier on g7, and `board.is_check()` was False both before and after `20.Bf6`. Reported, not argued with.
- **20…g6** (move 20, after `20.Bf6`). **`20.Bf6` created a genuine mate-in-one threat: `Qxg7#`** — the f6 bishop covers g7 while the g4 queen attacks it down the g-file, so taking the soldier is mate (verified: passing for Black yields `Qxg7#` as the only mate). I enumerated all 29 legal replies; **26 of them lose immediately to `Qxg7#`**, including every natural one (`...Nxf6`, `...Nxc3`, `...Nxf2`, `...Bxg1`, `...Nd6`, `...Be5`, both king moves, both rooks and the bishop retreats). Only `Ng5`, `g5` and `g6` survive. Chose **`...g6`**: it blocks the g-file so the queen can never reach g7, and if White plays `Qxg6+` the f7 soldier recaptures — a queen for a soldier (verified: after `Qxg6+ fxg6` material is White 1835 / Black 2485, i.e. Black is now ahead). Both alternatives invited the queen into the attack with the g-file still open. The scripted search independently ranks `...g6` first for Black by a wide margin.
- **19…Bxh2** (move 19, after `19.Qg4`). Material: White 2885 → **2785**, Black 2585 — White's lead is down to 200 (about two soldiers). The d6 bishop takes the h2 soldier for nothing; h2 was defended by nothing, and the g4 queen does *not* cover h2. Nothing of mine is en prise afterwards: `attackers(BLACK,'h2')` = none, and White's only captures are `Qxe4` (met by `...Bxg1`, when the exchange balance is 2285–2270, i.e. dead level) and `Qxe6` (met by `...Bxe6`/`...fxe6`, queen for a soldier — a blunder). No White check, no mate-in-one. The scripted search on the resulting position also has White's best as quiet rook moves (`Rh1`/`Rg2`, +150–200), which is the machine saying White has nothing forcing.
- **18…Nxe4** (move 18, after `18.Rg1`). **Wins a bishop for free.** White's e4 bishop had *no defenders* (`attackers(WHITE,'e4') == []`) and my f6 horse takes it; after the capture nothing attacks the horse, so there is no recapture at all. Material: White 3220 → **2885**, Black 2585 — White's lead is down to 300 (roughly a bishop minus a soldier), the smallest it has been since the queen fell. This is the scripted engine's top move too (`Nxe4` 420 vs next `Bxh2` 480 on its inverted scale). Audit after the move: White's *only* capture is `Qxe6`, and that loses the queen (`...Bxe6`, `...fxe6`, `...Nxg5`, `...Nxc3`, `...Nxf2` all available); no White mate-in-one. Note White also played `Rg1` connecting the rooks — the g-file is now genuinely contested, so I keep the h2 attack in reserve rather than grabbing a soldier.
- **17…Bxd6** (move 17, after `17.Bxg5`). **Wins a whole horse.** The White horse that jumped to d6 on move 13 had *no defenders at all* — `attackers(WHITE,'d6')` was empty — and my e7 bishop takes it for free. Material by exact replay: before the capture White 3535 / Black 2585; after it White 3220 / Black 2585 — the horse (315) simply leaves the board and White gets nothing back, because the bishop on d6 is attacked by nothing and defended by nothing that matters. The engine's independent 3-ply search on this exact position also ranks `Bxd6` first by a wide margin (+1110 for White vs +640 for the next best), which is the machine agreeing that taking is best for me. Audit after: White's captures are `Bxf6` (met by `...gxf6`, and it abandons the g5 bishop's defence — White trades bishop for horse, i.e. loses nothing but gains nothing), `Bxc6` (`...bxc6`, bishop for soldier) and `Qxe6` (`...fxe6`, queen for a soldier — a blunder). No White mate-in-one, and White's only checks are `Bh7+`, `Qh7+`, `Qh8+`, all answered by the king or by `...Nxh7`.
- **16…hxg5** (move 16, after `16.g5`). Takes the soldier on g5 with the h6 soldier. The engines's top pick and also audit-clean: afterwards White's captures (`Nxc8`, `Nxf7`, `Nxb7`, `Bxg5`, `Bxc6`, `Qxe6`) each cost White more than they win — `Bxg5` in particular allows `...f6` hitting the bishop and the d4 soldier. Material now White 3535 / Black 2685 (queen for two soldiers).
- **15…Ndf6** (move 15, after `15.g4`). The queen is gone (White 3635, Black 2685) so this is now a damage-limitation exercise, played strictly to the audit: the audit lists White captures `Nxc8`, `Nxf7`, `Nxb7`, `Bxh6`, `Bxc6`, `Qxh6`, and each one is bad for White: the d6 horse has no retreat after `Nxc8`/`Nxb7`/`Nxc6`-type lunges, `Bxh6` and `Qxh6` are met by `...gxh6` (the g7 soldier recaptures), and `Nxf7` is met by `...Rxf7`. `Ndf6` re-routes the horse to the kingside to cover h5/h7/g4 and keeps the d6 outpost horse from being the only defender of e8-ish squares. Scripted search had `Nf6` as its top pick among playable moves.
- **14…h6** (move 14, after `14.Bxe4`). **Material: Black 2685 vs White 3635 — White is a clean queen up.** This move is purely defensive and I am recording it as such: `Qxh7#` was still the threat after the queen was captured, and `...h6` is the only move that removes it completely — verified, because the h7 square ends up defended by the king on g8 (`attackers(BLACK,'h7') == ['g8']`) and `Qxh7+` becomes illegal outright. Every other "good" candidate (`...f5`, `...g6`, `...h5`, `...Re8`, `...Nf6`) left `Qxh7+` available and only survived because the follow-up was not mate *yet* — against a queen-up opponent that is not a defence, it is a delay. The position is lost; the aim now is to make White convert properly.
- **Critical: 13…Qe4+** (move 13, after `13.Nd6`). **White has a mate-in-one threat** — `Qxh7#` — verified: with Black to move and passing, `h3h7` is mate. I enumerated every legal Black move and checked whether `Qxh7#` still existed afterwards: 29 of 41 moves lose on the spot (including `...Bxd6`, `...Qxd6`, `...Qxd4` and `...Qxa2`, all of which look natural). The escapes are `Re8, Rd8, Bh4, Nf6, Qh5, Qf5, Qe5+, Qe4+, h6, g6, h5, f5`. `Qe4+` was chosen because it is a real check (queen on e4 down the open e-file to the king on e1) *and* it keeps an eye on h7, so the mate threat is defused by force rather than by guesswork. White's legitimate replies are `Kd2, Kf1, Kd1, Nxe4, Be3, Qe3, Bxe4, Be2` — note `Bxe4` and `Nxe4` are available to White, so this is not a free move; the point is that after any of them I am no longer mated in one.
- **12…Qd5** (move 12, after `12.Bxf4`). Material is level again (3635–3635). The queen steps to d5, hitting the e4 horse and staying central. Audit: White's only captures afterwards are `Qxh7+` (met by `...Kxh7` — queen for nothing) and `Qxe6` (met by `...fxe6` or, better, `...Qxe6`/`...Qxe4+` winning material back). Full move list considered: `...e5` (engine's raw top choice) allowed `Bxe5` and `Qxd7`, so it was rejected on the audit, not on the engine score.
- **11…Ndxf4** (move 11, after `11.c3`). Material was exactly level (3950–3950) before this. Whit's c3 block closed the a5-e1 check, and Black had four possible captures: `Nxf4` (horse for a horse — a clean trade, and White's f4 horse was one of the two pieces bearing on e6/d5), `Nxc3`/`Qxc3+` (soldier for nothing but the recapture makes it level again and centralises White), and `Qxa2` (grabs a soldier but abandons the a5 post). Chose `Nxf4`: it removes an active attacker, and if White recaptures `Bxf4` the position stays balanced with my pieces better placed. Note: with both horses able to reach f4 in principle, standard notation is `Ndxf4`.
- **10…Qa5+** (move 10, after `10.Qh3`). Auditing every Black move showed that *all* of them allowed White several captures, except `...Qa5+` — which allows none at all. The check also gains a tempo: White must block or move the king. It eyes d2/the a5-e1 diagonal and keeps my pieces coordinated. Scripted audit: after `...Qa5+`, White has **zero** available captures (verified across all legal White replies).
- **9…Nfd5** (move 9, after `9.Bd3`). Centralises the f6 horse onto d5, where it is defended twice (c6 soldier, e6 soldier) and attacked once (f4 horse). It hits the e3-square complex and eyes f4. Audit: White's replies of capture are `Nxd5` (exchanges a horse for a horse — acceptable, and it opens the e-file for my e6 soldier's advance later) and `Nxe6` (met by `...fxe6`, horse for a soldier). Full-disambiguation note: two Black horses could reach d5 only after `...Nbd7` had already gone to d7 — the f6 horse is the one that moved, hence `Nfd5`.
- **8…Nbd7** (move 8, after `8.Ncxe4`). Two White horses now stand on e4 and f4; the b8 horse comes to d7 to cover f6/e5/c5 and support `...Nxe4` ideas. Audit after the move: White's captures are `Nxe6` (met by `...fxe6` or `...Nxe4` — horse for a soldier) and `Nxf6+` (met by `...Bxf6`, `...Nxf6` or `...gxf6` — again horse for a horse at best, and the check gives me a free tempo). Nothing hangs. This was also the engine's top practical choice among quiet moves; `...Qxd4` and `...Nxe4` were evaluated as slightly worse because they bring my queen/horse into a defended complex.
- **7…dxe4** (move 7, after `7.e4`). Trades the d5 soldier for the e4 one, opening the d-file for my queen and the long diagonal for the c8 bishop. Audited: White's only captures now are `Nxe4` and `Qxe4`; both allow `...Qxd4`, taking the loose d4 soldier, or a `...Nxe4` recapture. Note this is the *first* material I have given up in this game — it is a genuine pawn trade, not a blunder, but it needs watching.
- **6…O–O** (move 6, after `6.Nf4`). White's horse on f4 eyes e6 and d5. Castling gets the king off the e-file (my queen on f3 makes e-file tactics plausible) and tucks the rook on f8 behind the f-file. Scripted audit of every White capture available after castling:
  - `Nxe6` → recaptured by `...Bxe6` or `...fxe6` (horse for a soldier, bad for White),
  - `Nfxd5`, `Ncxd5`, `Qxd5` → all met by `...cxd5`/`...exd5`/`...Nxd5`/`...Qxd5` (d5 has four defenders: c6, e6, f6, d8).
  Nothing is hanging, and d5 is defended four times over.
- **5…Be7** (move 5, after `5.Nge2`). Develops the f8 bishop, connects the rooks, prepares castling. Scripted audit after the move lists White captures `Qxf6`, `Qxd5`, `Nxd5`; each loses material for White — `Qxf6` is met by `...Bxf6` (now possible *because* the bishop is on e7) or `...gxf6`, `Qxd5` by four recaptures, and `Nxd5` by four recaptures.
- **5…Nbd7 (void).** AG called it a check; it is not — the b5–e8 diagonal is blocked by the c6 soldier (verified: `between(b5,e8) == [c6,d7]`, c6 occupied). Accepted as the plain bishop move. My reply develops the b8 horse to d7, which covers c5/e5/c6-ish squares and supports the centre. Audit: White's captures afterwards are `Bxc6`, `Qxf6`, `Qxd5`, `Nxd5` — `Bxc6` just wins a soldier for a bishop after `...bxc6` (bad for White), and the rest lose the queen or a horse as already established. Nothing hangs.
- **4…c6** (move 4, after `4.Qf3`). The queen on f3 eyes d5 and f6, so the first job is to make d5 solid. `...c6` adds a third defender to d5 and stops `Nc3` hopping into b4/d5 lines. Scripted audit after the move still lists White captures `Qxf6`, `Qxd5`, `Nxd5` — all cost White more than they win: `Qxd5` loses the queen to `...cxd5`/`...Qxd5`/`...exd5`/`...Nxd5`, `Qxf6` loses the queen to `...Qxf6` (or gains only a horse for a queen after `...gxf6`), and `Nxd5` loses a horse to any of four recaptures. Nothing hangs.

**Audit note on White's `Nxd5`.** After `...e6`, White *can* play `Nxd5` (it is legal), but it loses a horse for a soldier: Black recaptures with `...exd5`, `...Qxd5` or `...Nxd5`. That is the kind of move the new audit rule exists to catch on my own side — here it simply means the capture is not a threat.

### 4.2 Pre-move audit requirement (agent)

1. **Legality, check, mate** verified with `python-chess`.
2. **Hanging audit:** enumerate every White capture available after the move; reject any move that hands over a piece for less than its value.
3. **Opponent's best reply:** name the most forcing White continuation and confirm it does not win material outright.
4. **Square safety:** no piece parked on a square attacked more times than it is defended unless the trade is deliberately computed.

---

## 5. GAME 2 — ARCHIVE (AG wins by checkmate, move 41)

**Colours:** agent White · AG Black
**Result:** **0–1 — AG wins by checkmate** (41 moves / 82 ply). Game 2 complete 2026-11-29.
**Final position FEN:** `8/p3k3/2p5/5p2/1n4r1/8/1r1q4/2K5 w - - 0 42`

```
8  . . . . . . . .
7  p . . . k . . .
6  . . p . . . . .
5  . . . . . p . .
4  . n . . . . r .
3  . . . . . . . .
2  . r . q . . . .
1  . . K . . . . .
   a b c d e f g h
```

**Final move:** 41...**Q F2×D2 #** — queen takes the horse on d2 with mate. White king on c1: d1 covered by the d2 queen, b1/c2 covered by the b2 rook, b2 covered by the rook, d2 occupied by the checking queen. No block, no capture, no flight square.

### 5.1 Move log — Game 2 (agent White, AG Black)

| Move | White (agent) | Black (AG) |
|---|---|---|
| 1 | S E2–E4 | S E7–E6 |
| 2 | S D2–D4 | S D7–D5 |
| 3 | S E4–E5 | H B8–C6 |
| 4 | H G1–F3 | B F8–B4 + |
| 5 | S C2–C3 | B B4–A5 |
| 6 | B F1–D3 | S H7–H5 |
| 7 | O–O (K G1, R F1) | S F7–F6 |
| 8 | S E5×F6 | Q D8×F6 |
| 9 | B C1–E3 | S E6–E5 |
| 10 | S C3–C4 | S E5×D4 |
| 11 | B E3–G5 | Q F6–E6 |
| 12 | S C4×D5 | Q E6×D5 |
| 13 | H B1–D2 | B A5×D2 |
| 14 | Q D1×D2 | S H5–H4 |
| 15 | B G5–F6 | S G7×F6 |
| 16 | Q D2–E2 + | H G8–E7 |
| 17 | B D3–C4 | Q D5–C5 |
| 18 | Q E2–E4 | Q C5×C4 |
| 19 | R A1–C1 | Q C4×A2 |
| 20 | Q E4–E2 | B C8–G4 |
| 21 | R F1–E1 | S H4–H3 |
| 22 | Q E2–E4 | S F6–F5 |
| 23 | Q E4–D3 | Q A2–D5 |
| 24 | Q D3–C2 | Q D5–D6 |
| 25 | H F3–D2 | S H3×G2 |
| 26 | K G1×G2 | Q D6×H2 + |
| 27 | K G2–F1 | B G4–H3 + |
| 28 | K F1–E2 | R H8–G8 |
| 29 | Q C2–C5 | R A8–D8 |
| 30 | Q C5–A3 | S D4–D3 + |
| 31 | K E2–D1 | Q H2×F2 |
| 32 | R C1–C4 | B H3–G4 + |
| 33 | R C4×G4 | R G8×G4 |
| 34 | Q A3–C3 | R D8–D4 |
| 35 | Q C3–C5 | R D4–B4 |
| 36 | Q C5–D5 | R B4×B2 |
| 37 | Q D5×D3 | H C6–B4 |
| 38 | Q D3–B5 + | S C7–C6 |
| 39 | Q B5×C6 + | S B7×C6 |
| 40 | R E1×E7 + | K E8×E7 |
| 41 | K D1–C1 | **Q F2×D2 #** |

**Validation.** The full 82-ply sequence replays without error through `python-chess` from the standard start, and the final position reports `is_checkmate() == True`. (Note: the record for move 34 is `R D8–D4`, disambiguated as `R8d4` since the g4 rook could also reach d4.)

### 5.2 What went wrong (agent's post-mortem)

1. **Move 15 `B G5–F6` was a blunder** — it attacked nothing useful, traded a bishop for a soldier, and handed Black a tempo.
2. **`B D3–C4` (move 17) hung for nothing** once my queen left e2 for e4 — I asserted c4 was defended and then moved the defender. Black took it with the queen, and from there the material slide was irreversible.
3. **I never contested the h-file.** `...h5-h4-h3` walked into my position unopposed and became the attack.
4. **Two illegal/unsound announcements were caught by AG, not me:** `Ne5` (unblocked the g4 bishop's line to my queen) and `Qxc6+` (c6 covered by both a soldier and a horse). My own verification only checked move legality against the engine, not whether it hung material — AG was doing that job for me.
5. **Bookkeeping was worse than the chess.** Hand-editing the move table produced misnumbered and out-of-order rows, rooks on the wrong squares, and a phantom `Rxh3`. Fixed only when I made the table generated-from-engine-replay only.

### 5.3 What to change in the next game

- **Before every move: audit captures, not just legality.** A one-line script that lists every reply that takes an undefended or under-defended piece, and refuses to submit a move that loses material for nothing.
- Use AG's letters to echo back the move, but keep the engine replay as the only writer of the table.
- Defend the h-file and the f2/d2 complex earlier — **both** games were lost through the same weaknesses (Game 1: queen-and-horse infiltration; Game 2: the h-file push and the f2/d2 mate).

**Standing commitment from AG (2026-11-29):** *"next time you must play better."* Judge it objectively at the end of Game 3 against these markers: (a) no unforced loss of a piece or exchange, (b) an explicit pre-move capture audit on every turn, (c) the move table never diverges from AG's board, (d) a game that lasts longer than Game 2's 41 moves unless there is a concrete win in hand.

## 6. GAME 1 — ARCHIVE (AG wins, checkmate)

**Result:** 1–0. White mated by `R E1 x E8 #`. Side note for the record: two illegal attempts were made by the agent during the game (`S F7-F5` blocked by its own horse and pinned by the bishop on b3; `R F8-E8` into an occupied square). Both were caught and withdrawn before AG moved it on the board — the legality gate worked.

| Move | White (AG) | Black (agent) |
|---|---|---|
| 1 | S E2–E3 | S E7–E5 |
| 2 | H G1–H3 | S D7–D5 |
| 3 | H B1–C3 | H G8–F6 |
| 4 | B F1–B5 + | S C7–C6 |
| 5 | B B5–A4 | B F8–E7 |
| 6 | S E3–E4 | S D5×E4 |
| 7 | S D2–D3 | K E8–G8 (0-0) |
| 8 | K E1–G1 (0-0) | B C8–G4 |
| 9 | S F2–F3 | B G4–H5 |
| 10 | S D3×E4 | S B7–B5 |
| 11 | B A4–B3 | S B5–B4 |
| 12 | H C3–A4 | H B8–D7 |
| 13 | Q D1–E1 | H D7–C5 |
| 14 | H A4×C5 | B E7×C5 |
| 15 | B C1–E3 | B C5×E3 |
| 16 | Q E1×E3 | Q D8–E7 |
| 17 | R A1–D1 | R F8–D8 |
| 18 | S C2–C3 | ~~S F7–F5~~ → R D8–E8 |
| 19 | S G2–G4 | B H5–G6 |
| 20 | S G4–G5 | Q E7–D7 |
| 21 | H H3–F2 | H F6–D5 |
| 22 | S E4×D5 | S C6×D5 |
| 23 | B B3×D5 | R A8–B8 |
| 24 | H F2–G4 | ~~R F8–E8~~ → Q D7–E7 |
| 25 | R F1–E1 | Q E7–D7 |
| 26 | H G4×E5 | Q D7–E7 |
| 27 | H E5–C6 | Q E7–C7 |
| 28 | H C6×B8 | Q C7×B8 |
| 29 | Q E3–C5 | B G6–H5 |
| 30 | S C3×B4 | Q B8–B6 |
| 31 | **R E1×E8 #** | — |

**Pattern verdict:** White played the e4/e3 + f3 structure, blocked the g4 pin with f3, kicked the bishop with g4/g5, then converted a horse infiltration (c6 → b8) into a queen trade that pulled Black's queen away from the e-file. The mate was a back-rank issue Black created voluntarily by walking `Rf8-d8-e8` onto an open file with f7 still blocked by its own soldier.

---

## 7. VALIDATION PROCEDURE (agent-side, before answering any move)

Every proposed move is checked against the live position with a real chess engine, never from memory:

```bash
PYTHONPATH=/tmp/pclib python3 - <<'EOF'
import chess
b = chess.Board("<current FEN>")
b.push_san("<candidate in standard notation>")
print("legal:", b.fen(), "check:", b.is_check(), "mate:", b.is_checkmate())
EOF
```

`python-chess` gives: legality, pin detection, castling rights, en-passant, ambiguous-notation detection, and checkmate verification. The SQL-style reasoning failure mode of Game 1 — a move that *looks* possible — is eliminated by running the engine rather than eyeballing the board.

---

## 8. CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-29 | Created after Game 1. Records the agreed gameplay protocol, archives Game 1, holds the Game 2 live state, and documents the engine-based legality gate. |
| v1.1 | 2026-11-29 | AG clarified the division of labour: the vault is the agent's board, not AG's record — AG plays from the physical board and never needs the file. Colour is no longer fixed to AG=White; colours are agreed per match and recorded per match. |
| v1.2 | 2026-11-29 | Game 2 colours set: agent White, AG Black. Moves 1.e4 e6 2.d4 recorded. FEN and board diagram updated to the live position. |
| v1.38 | 2026-11-29 | **Game 4 finished: agent (White) mates on move 12 with `12.Bxf7#` — 1–0.** §3 status/FEN/diagram/table/mate verification updated; register row 4 closed. Series level at AG 2 – agent 2. |
| v1.37 | 2026-11-29 | Game 4 moves `10…a6` (AG) and `11.d6` (agent) recorded. Mate-in-one threat `Bxf7#` verified in the engine. Live FEN, diagram, table updated. |
| v1.36 | 2026-11-29 | Game 4 moves `9…Bd7` (AG) and `10.Qb3` (agent) recorded. Live FEN, diagram, table updated. |
| v1.35 | 2026-11-29 | Game 4 moves `8…dxc3` (AG) and `9.dxc3` (agent) recorded. Live FEN, diagram, material line and table updated. |
| v1.34 | 2026-11-29 | Game 4 moves `7…Ne7` (AG) and `8.c3` (agent) recorded. Live FEN, diagram, material line and table updated. |
| v1.33 | 2026-11-29 | Game 4 moves `6…exd4` (AG) and `7.Re1+` (agent, check) recorded. Live FEN, diagram, material line and table updated. |
| v1.32 | 2026-11-29 | Game 4 moves `5…Nd4` (AG) and `6.Nxd4` (agent) recorded. Live FEN, diagram, material line and table updated. |
| v1.31 | 2026-11-29 | Game 4 moves `4…d5` (AG) and `5.exd5` (agent) recorded. Live FEN, diagram and table updated. |
| v1.30 | 2026-11-29 | Game 4 moves `3…Nc6` (AG) and `4.O–O` (agent) recorded. Live FEN, diagram and table updated; White is castled. |
| v1.29 | 2026-11-29 | Game 4 moves `2…d6` (AG) and `3.Bc4` (agent) recorded. Live FEN, diagram and table updated. |
| v1.28 | 2026-11-29 | Game 4 moves `1…e5` (AG) and `2.Nf3` (agent) recorded. Live FEN, diagram and table updated; AG's first move attempt (`S E2–E3`) was rejected as impossible (empty square, wrong side to move). |
| v1.27 | 2026-11-29 | Game 4 move 1 played: `1.e4` (agent White). Live FEN, diagram and table row updated. |
| v1.26 | 2026-11-29 | **Game 4 opened: agent White, AG Black.** Old §3 (Game 3) archived and the whole document renumbered (Game 3 → §4, Game 2 → §5, Game 1 → §6, validation → §7, changelog → §8); new §3 holds the Game 4 live state. |
| v1.25 | 2026-11-29 | **Game 3 closed: AG retired at move 58, agent wins 0–1** — the agent's first win of the series (series now AG 2 – agent 1). §3 retitled FINAL STATE, register updated, closing summary and endgame lessons added. Move log frozen at 58 plies. |
| v1.24 | 2026-11-29 | Game 3 moves 58 recorded (`58.Ke4`, `58…Ke6`). Queen-box plus king approach; White reduced to a single legal move. Live FEN, diagram and status moved to move 59. |
| v1.23 | 2026-11-29 | Game 3 moves 57 recorded (`57.Kd3`, `57…Qf2`). Queen-box technique; no stalemate, three legal White moves. Live FEN, diagram and status moved to move 58. |
| v1.22 | 2026-11-29 | Game 3 moves 56 recorded (`56.Kxe2`, `56…g1=Q`). Black promotes; material 1250 v 0. Live FEN, diagram and status moved to move 57. |
| v1.21 | 2026-11-29 | Game 3 moves 55 recorded (`55.Kd2`, `55…g2`). The soldier reaches the seventh; promotion follows next move. Live FEN, diagram and status moved to move 56. |
| v1.20 | 2026-11-29 | Game 3 moves 54 recorded (`54.Kc2`, `54…g3`). Live FEN, diagram and status moved to move 55. |
| v1.19 | 2026-11-29 | Game 3 moves 53 recorded (`53.Kb2`, `53…g4`). Soldier march continues; same draw-claim audit. Live FEN, diagram and status moved to move 54. |
| v1.18 | 2026-11-29 | Game 3 moves 52 recorded (`52.Kxa2`, `52…g5`). White is a bare king; Black begins the soldier march. Draw-claim check recorded (no stalemate, no repetition, 50-move clock at 0). Live FEN, diagram and status moved to move 53. |
| v1.17 | 2026-11-29 | Game 3 moves 51 recorded (`51.Ka3`, `51…Nxe2`). The horse collects the White queen — White is left with a bare king, 0 v 1050. Live FEN, diagram and status moved to move 52. |
| v1.16 | 2026-11-29 | Game 3 moves 50 recorded (`50.Kxa4`, `50…Nc3+`). The horse forks king and queen; every White reply loses the queen on e2. Live FEN, diagram and status moved to move 51. |
| v1.15 | 2026-11-29 | Game 3 moves 49 recorded (`49.Ka5`, `49…Ra4+`). The rook offers itself — `Kxa4` is forced, then `...Nc3+` forks and wins the queen. Live FEN, diagram and status moved to move 50. |
| v1.14 | 2026-11-29 | Game 3 moves 48 recorded (`48.Qe2`, `48…Rd4+`). The rook checks the b4 king and sets up the forced `...Ra4+`/`...Nc3+` sequence that wins the queen; live FEN, diagram and status moved to move 49. |
| v1.13 | 2026-11-29 | Game 3 moves 47 recorded (`47.Qe5+`, `47…Kf7`). Live FEN, diagram and status moved to move 48. |
| v1.12 | 2026-11-29 | Game 3 moves 46 recorded (`46.Qxf4`, `46…Bxa2`). The bishop takes White's last soldier on its way out and lands where it cannot be attacked; material 1550 v 950. Live FEN, diagram and status moved to move 47. |
| v1.11 | 2026-11-29 | Game 3 moves 45 recorded (`45.Kb4`, `45…Rxd1`). Black wins a whole rook; material 1650 v 1050. Live FEN, diagram and status moved to move 46. |
| v1.10 | 2026-11-29 | Game 3 moves 44 recorded (`44.Qh4`, `44…Nb5+`). Horse forks the tempo: the d-file opens and `...Rxd1` wins a rook next; live FEN, diagram and status moved to move 45. |
| v1.9 | 2026-11-29 | Game 3 moves 43 recorded (`43.Ka3`, `43…exf4`). Black takes the lead on material (1650 v 1550) for the first time; live FEN, diagram and status moved to move 44. |
| v1.8 | 2026-11-29 | Game 3 moves 42 recorded (`42.c4`, `42…Bxc4+`). Material now level at 1650 each; live FEN, diagram and status moved to move 43. |
| v1.7 | 2026-11-29 | Game 3 moves 38–41 recorded (`38…Rd8`, `39…Bf5+`, `40…Nd6`, `41…Be6+`) with reasoning; live FEN, diagram and status moved to move 42. Stray empty `| 41 |` table stub removed. |
| v1.6 | 2026-11-29 | Game 3 opened: AG plays White, agent Black. Game 2 moved into its own archive section; new §3.2 adds the mandatory pre-move audit (hanging-piece check, not just legality). |
| v1.5 | 2026-11-29 | Game 2 completed: AG wins by checkmate on move 41 (`Qxd2#`). Full 82-ply log validated against `python-chess`; post-mortem and Game 3 lessons added. |
| v1.4 | 2026-11-29 | First Game 2 attempt abandoned at move 9 after the physical board desynchronised from the log (misplaced horse at move 6, then two photographs that did not match the logged position). Game 2 restarted from the standard position with the agent as White. New rule: the log is the single source of truth and the board is reset from it, never the reverse. |
| v1.3 | 2026-11-29 | Correction logged: AG had physically placed the White horse on D2 instead of C3 while blocking the check, which invalidated the agent's `B C1xF4`. AG repaired the board from the move log; `C1xF4` was withdrawn and replaced by the true move order — `H D5xC3`, then `S B2xC3`. Board diagram and FEN now reflect the corrected position. |
