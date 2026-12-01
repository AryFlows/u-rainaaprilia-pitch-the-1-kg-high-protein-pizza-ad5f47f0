# Frost Kilo: a 1 kg high-protein pizza pitch (594 characters, gate cap 600).
import os

ENTRY = (
    "One kilo, ~140g protein, zero diet-pizza sadness: this 1 kg high-protein pizza eats like a cheat meal.\n\n"
    "Knead 250g bread flour with 150g 0% Greek yogurt: a two-minute crust that blisters, chews and crisps. "
    "Blend 80g cottage cheese into 40g passata for a bright, creamy sauce. "
    "Pile on 180g chicken breast, 150g part-skim mozzarella, 30g parmesan, 120g mushrooms, peppers and onion.\n\n"
    "Bake 12 minutes at 250C on a preheated tray until the cheese bubbles and pulls; finish with basil and chili honey. "
    "Eight slices, ~17g protein each: home oven, one supermarket run, no special kit. Bake it tonight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
