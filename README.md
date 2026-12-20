# Snooze Alarm Text

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/dian566/snooze-alarm-dec20/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/dian566/snooze-alarm-dec20/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)

A one-line text from an alarm clock after the fifth snooze, built for the
[make.fun](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
bounty "The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze".

Running `main.py` writes the entry line to `/output/entry.txt`. The program
validates the line (single line, at most 139 characters, names the fifth
snooze, the 9am meeting, the blanket and the cold floor) before writing it,
so a malformed entry fails loudly instead of silently.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
