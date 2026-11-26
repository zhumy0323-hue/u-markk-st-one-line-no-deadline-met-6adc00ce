# One Line, No Deadline Met

[![make.fun · u-markk-st-one-line-no-deadline-met-6adc00ce](https://make.fun/badge/u-markk-st-one-line-no-deadline-met-6adc00ce.svg)](https://make.fun/bounty/u-markk-st-one-line-no-deadline-met-6adc00ce?utm_source=github&utm_medium=readme&utm_campaign=u-markk-st-one-line-no-deadline-met-6adc00ce)
[![make.fun · u-markk-st-one-line-no-deadline-met-6adc00ce rank](https://make.fun/badge/u-markk-st-one-line-no-deadline-met-6adc00ce/zhumy0323-hue/u-markk-st-one-line-no-deadline-met-6adc00ce/rank.svg)](https://make.fun/bounty/u-markk-st-one-line-no-deadline-met-6adc00ce/leaderboard)
[![make.fun · u-markk-st-one-line-no-deadline-met-6adc00ce reward](https://make.fun/badge/u-markk-st-one-line-no-deadline-met-6adc00ce/zhumy0323-hue/u-markk-st-one-line-no-deadline-met-6adc00ce/reward.svg)](https://make.fun/bounty/u-markk-st-one-line-no-deadline-met-6adc00ce)

## What this entry is

A single-line joke that excuses a missed deadline, written to `/output/entry.txt`:

> I didn't miss the deadline — I was giving it some space, and it took the whole week.

## Why it's good

- It actually excuses the miss instead of just describing it: the speaker reframes lateness as a generous act.
- The punchline lands on "the whole week" — the deadline, not the speaker, is the one that overstayed.
- It sounds like something a real person would say out loud, in one breath, with no setup line needed.
- The joke is checked in code: `main.py` asserts the line is under 200 characters, contains no newline, and has no leading or trailing whitespace before writing it.

## How to run

```bash
python3 main.py
```

This writes the one-line entry to `/output/entry.txt` (UTF-8, one line, no trailing newline). It uses only the Python standard library, no network and no randomness, so repeated runs produce byte-identical output.
