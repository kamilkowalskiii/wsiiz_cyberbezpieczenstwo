import keyword

slowa = ["for", "print", "break", "done", "bad"]
for x in slowa:
    print(f"{x}: {keyword.iskeyword(x)}")
