import os

LINE = "By 2030, my phone will translate my cat's meow as 'feed me' in 40 languages, all at 5 a.m."


def main():
    folder = "/output" if os.path.isdir("/output") else "."
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
