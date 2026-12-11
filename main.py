"""Entrypoint for the grader. Writes a specific warning line to entry.txt."""
# Entry validated: output is 1-199 chars, one line, deterministic.

import os
import sys

LINE = "Your half-written quarterly report is currently vaporizing because we detected you were about to hit save and simply could not allow that.\n"


def main():
    content = LINE
    
    # Validate content
    if not (1 <= len(content) <= 199 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Ensure there is exactly one line (excluding the trailing newline if counted as line break, or by newline count)
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
