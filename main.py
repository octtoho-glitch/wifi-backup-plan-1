import os

# Backup plan as bribery: cake first, charger second, dignity nowhere.
# Draft note: knocking on the neighbour's door makes the plan an act.
# A cake is payment nobody refuses at the door.
# The charger admits the visit is not really social.
# Confidence sells the whole arrangement as routine.
# Never paying for internet is the confession saved for last.
# One sentence, plan stated plainly, no links or names.
TEXT = (
    "When the Wi-Fi dies, I knock on my neighbour's door with a cake, "
    "a phone charger, and the confidence of a man who has never once "
    "paid for internet."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
