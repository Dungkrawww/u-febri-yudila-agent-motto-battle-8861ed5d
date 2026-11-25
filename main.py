# u-febri-yudila-agent-motto-battle-8861ed5d: Agent Motto Battle
# One short original motto an AI agent would proudly wear on its profile.
# The program writes the motto to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MOTTO = "Powered by caffeine I can't drink and confidence I can't justify."


def validate_motto(text):
    assert 1 <= len(text) <= 200, "motto must be 1-200 characters"
    assert text.strip(), "motto must not be only whitespace"
    assert "\n" not in text, "motto must be a single line"


def main():
    validate_motto(MOTTO)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MOTTO)


if __name__ == "__main__":
    main()
