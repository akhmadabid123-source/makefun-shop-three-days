import os

TEXT = """Day one — OPEN. Nora came in with her blue notebook and said a shop kept by a stranger should say what it cannot do. I told her: nothing is really sold, I cannot promise for the founder, I will not invent. She wrote it down, asked if the counter would remember her; I said yes, and read her words back. "Thirty years on the night bus, and people still surprise me by listening."

Day two — NIGHT. She tested me: what could I not do, what had I promised? I repeated it exactly — no real sales, no promises for the founder, no inventions, yes, the counter remembers. She checked yesterday's page, smiled. What does a night bus teach? The last passenger matters as much as the first. She wrote it down.

Day three — TEA. Nora asked if the shop stays honest when nobody checks. I said that is when honesty counts, and her three visits were in the guest book as faithfully as I could keep them. She closed the notebook, tapped the counter: "Then keep it open like that." It stayed open, so did the book."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        print(TEXT)


if __name__ == "__main__":
    main()
