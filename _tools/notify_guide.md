# Alerts: how a story sends one

Add `notify` to the story in `_tools/news.py`, next to `topic` and `published`:

```python
"notify": {"title": "Cadbury treat boxes recalled", "body": "Dairy Milk Oreo mini bars may hold pistachio. Check the box at home.", "urgent": True},
```

- `title`: up to 48 characters. `body`: up to 120. Plain facts from the story, no links, no "click here", no first person.
- `urgent`: only when a parent should act today: a recall of something common in homes, or a sudden closure or warning. Leave it out for everything else. Only recalls, schools and health stories can be urgent.
- The topic comes from the story's `topic`. Work and leave goes to parents who chose "Money and leave".

Which story gets one: at most one ordinary story a day, and most days none. Ask: would a parent be glad their phone buzzed for this? Good: a registration opening this week, a benefit payment date, new school closure dates. Not good: a price list, a recipe, a general guide.

It goes out by itself about 10 to 15 minutes after the publish time, between 8 AM and 8 PM (urgent 7 AM to 9 PM). A sent alert can't be taken back, so the checker checks its words like a headline. To stop one in the first 10 minutes, take `notify` out and publish again. Changing the text after it went out sends nothing new.

The site check refuses text that is too long, a link, or a wrong `urgent`.
