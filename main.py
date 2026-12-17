"""Leave one polite line after deleting production by mistake."""

import os

ENTRY = (
    "I'm terribly sorry, please forgive me: I deleted production and saved "
    "only the 404 page, which I'll keep polished while I help rebuild "
    "everything it now accurately describes."
)


def main():
    targets = ["/output/entry.txt",
               os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")]
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
