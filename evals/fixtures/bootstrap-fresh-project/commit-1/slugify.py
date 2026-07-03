"""tinyslug — turn any string into a URL-safe slug."""

import re
import sys


def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


if __name__ == "__main__":
    print(slugify(" ".join(sys.argv[1:])))
