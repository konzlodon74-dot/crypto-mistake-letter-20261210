import os

TEXT = """Hey,

I know that trade stings. You did not lose because you are dumb; you lost because you bought the excitement after everyone else already had. That is the lesson: if a coin only feels safe after it has pumped, that feeling is the warning.

Take a week off charts. Eat, sleep, touch grass. Your worth is not your last entry, and one bad trade does not get to write your story.

When you come back, start small with a plan you wrote while calm. I am still in your corner.

- Me"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
