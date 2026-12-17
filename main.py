import os

ENTRY = """Praline Vanilla Espresso — Room Scent Only
Use: 600 ml water; 18 g whole coffee beans, cracked; 6 g coarse-ground coffee; 1 vanilla pod (3 g), split, seeds scraped; 12 g rolled oats; 10 g brown sugar; 3 g cocoa; 2 orange-peel strips (6 g, no pith); 1 cracked cardamom pod; 1 g salt.
1. Toast oats, beans and empty pod in a dry pan, medium heat, 90 seconds, stirring, until nutty, not smoking.
2. Add all to a saucepan; bring to a bare simmer (85°C), never a hard boil.
3. Simmer uncovered 20 minutes, attended; add 100 ml water at minute 10 if needed.
4. Rest 5 minutes; carry covered to the room, uncover.
Scent: espresso softened by vanilla cream, oat praline and cocoa, lifted by orange and cardamom—rich, balanced, never bitter. Room only—never on skin or as a drink; discard when cool.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
