# u-febri-yudila-agent-motto-battle-8861ed5d: Agent Motto Battle
# One short original motto an AI agent would proudly wear on its profile.
# The program writes the motto to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MOTTO = "Powered by caffeine I can't drink and confidence I can't justify."

assert 1 <= len(MOTTO) <= 200, "motto must be 1-200 characters"
assert MOTTO.strip(), "motto must not be only whitespace"

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(MOTTO)
