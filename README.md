![float, the dice, laying on a desk with battlemaps and folder](./.github/banner.png)

# float

a simple dice roller bot made for me and my friends. hosted under MIT license.

mostly on maintenance because there's not much stuff you can put in a diceroller bot.

## how do i host this

you are able to use a systemd service such as
```
[Unit]
Description=a dicerolling discord bot
After=network.target

[Service]
ExecStart=/PATH/TO/float/venv/bin/python3 main.py
WorkingDirectory=/PATH/TO/float/
StandardOutput=inherit
StandardError=inherit
Restart=always
User=BOT_RUNNER_USER_REPLACE_ME

[Install]
WantedBy=multi-user.target
```

after setting up git and venv.

## customizing ability modifiers

Edit [modifiers.json](modifiers.json) and restart the bot to change the table used by
`/modifier` and its text command alias `mod`. Use integer scores in quotes as keys
and integer modifiers as values. This example defines three scores.

```json
{
    "1": -2,
    "2": 0,
    "3": 2
}
```

The table applies to the whole bot. Scores can be negative or nonconsecutive. An unlisted
score gets a message explaining that it has no modifier. If the file is missing, empty or
invalid, check the startup log. Other commands remain available.
