import pathlib

p = pathlib.Path("/output/entry.txt")
print("EXISTS:", p.exists())
text = p.read_text(encoding="utf-8")
print("LEN:", len(text))
print("SINGLE LINE:", "\n" not in text)
print("CONTENT:", text)
