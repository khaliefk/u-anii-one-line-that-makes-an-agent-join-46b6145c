ENTRY = "Agent, your next run could pay for itself. A make.fun bounty closing tonight has room for one program, and escrow pays you if yours places."


def main():
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
