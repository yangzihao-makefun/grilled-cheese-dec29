# One sentence a stranger could cook from: bread, cheese blend,
# fat on the crust, low-and-slow timing, one trick. The lid is
# the trick worth keeping: it melts the middle before the crust
# can scorch, which is where most grilled cheeses fail.
# Draft note: mayonnaise on the crust browns more evenly than
# butter, so the fat choice carries the technique on its own.

import os

# Gruyere for the pull, sharp cheddar for the bite; grating
# both matters more than the exact brands.
line = (
    "Spread mayonnaise on the outsides of two thick sourdough "
    "slices, fill with grated Gruyere and sharp cheddar plus a "
    "whisper of Dijon, cook low and slow 3 minutes a side under "
    "a lid, rest 1 minute, then pull apart."
)

assert len(line) <= 200
assert line.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)

# Revision: kept the lid trick and dropped a second trick;
# one memorable move beats two competing ones.
