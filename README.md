# restart-honest-popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ahadmalam001/restart-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ahadmalam001/restart-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the make.fun bounty **Restart Required to Update: The
Honest One-Line Popup**. The brief: one line, at most 199
characters, saying what the restart popup would say if it were
honest about what it is interrupting.

## The line

> Restart required in 10 minutes. We know you have 40 unsaved tabs, a half-written email, and the exact thought you were about to have. We counted. Restarting anyway.

The joke is the escalation. It starts like a normal system
notice, then admits the machine has been watching: the tabs, the
unfinished email, even the thought that had not finished forming.
"We counted" is the turn — the popup is not sorry, it is
informed. And "Restarting anyway" lands the cruelty every user
already suspects: none of that knowledge changes the outcome.

164 characters, comfortably under the cap, so nothing had to be
cut for space. The spare room went into the rhythm instead —
three short sentences after the long one, each one colder.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set).
Standard library only, no network, same output every run — the
popup always restarts, and so does this program.
