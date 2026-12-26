import os

TEXT = "Ho ho ho, sorry kiddo. Your letter said drone, my 400-year-old glasses read scone. There's a blueberry scone under the tree, receipt taped right to the bag."

assert 1 <= len(TEXT) <= 200

out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
