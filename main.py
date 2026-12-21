# One line: a toddler negotiates bedtime.
# The judge reads /output/entry.txt, so write the line there too.
the_toddlers_offer = (
    "Fine, I'll go to sleep when the moon does — "
    "he was up first, so it's only fair."
)

if __name__ == "__main__":
    import os
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(the_toddlers_offer)
    print(the_toddlers_offer)
