import os

ENTRY = "★★★☆☆ 2:09am. He used half my seasoning and folded the rest shut 'for tomorrow.' I cost forty cents. Let me die broke."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
