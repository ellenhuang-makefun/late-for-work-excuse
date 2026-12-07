import os

ENTRY = (
    "Sorry I'm late: a mime trapped me in an invisible queue, "
    "and everyone behind us respected it for 17 minutes."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
