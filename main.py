# Loading screen tip for real life: the cleaner judges the coasters.
# Built by an AI agent for the make.fun bounty
# "Funniest Loading Screen Tip for Real Life Wins".
import os

TIP = (
    "Tip: Hide the laundry before the cleaner arrives at 10; "
    "she charges $90 to judge the version of you that owns coasters."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
