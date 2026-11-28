from pathlib import Path


def find_and_remove_duplicates(input_path: Path, output_path: Path, case_sensitive: bool = True) -> dict:
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    seen = set()
    unique_lines = []
    duplicate_lines = []
    total_lines = 0

    with input_path.open("r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            if not line.strip():
                continue

            total_lines += 1
            key = line if case_sensitive else line.strip().lower()

            if key not in seen:
                seen.add(key)
                unique_lines.append(line)
            else:
                duplicate_lines.append(line)

    output_path.write_text("\n".join(unique_lines) + ("\n" if unique_lines else ""), encoding="utf-8")

    return {
        "total_non_empty": total_lines,
        "unique_count": len(unique_lines),
        "duplicate_count": len(duplicate_lines),
        "duplicates": duplicate_lines,
    }


def main():
    base_dir = Path(__file__).parent
    input_file = base_dir / "data.txt"
    output_file = base_dir / "unique.txt"
    report_file = base_dir / "sample_output.txt"

    if not input_file.exists():
        sample_data = [
            "ankit@example.com",
            "rahul@example.com",
            "ankit@example.com",
            "neha@example.com",
            "rahul@example.com",
            "priya@example.com",
        ]
        input_file.write_text("\n".join(sample_data) + "\n", encoding="utf-8")

    stats = find_and_remove_duplicates(input_file, output_file, case_sensitive=False)

    summary_lines = [
        "=== Duplicate Data Finder — Execution Summary ===",
        f"Total records processed : {stats['total_non_empty']}",
        f"Unique records saved  : {stats['unique_count']}",
        f"Duplicate records found : {stats['duplicate_count']}",
        "",
        "Duplicate entries detected:",
    ]

    if stats["duplicates"]:
        for item in stats["duplicates"]:
            summary_lines.append(f"  - {item}")
    else:
        summary_lines.append("  None")

    summary_text = "\n".join(summary_lines) + "\n"
    report_file.write_text(summary_text, encoding="utf-8")
    print(summary_text)


if __name__ == "__main__":
    main()