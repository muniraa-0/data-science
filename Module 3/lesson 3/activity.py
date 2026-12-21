import os

print("=== Science Class Note ===")
with open("science.note.txt", "r") as file:
    for line in file:
        print(line.strip())
print()

print("=== Word Count ===")
with open("science.note.txt", "r") as file:
    for line in file:
        words = line.split()
        print(f"{len(words)} words -> {words}")
print()

print("=== File Exustence Check ==="
      )
if os.path.exists("science.note.txt"):
    print("File exists.")
else:
    print(" file does not exist. Creating new file...")

print("=== Merging Files ===")
content = ""
with open("science.note.txt", "r") as file:
    content += "===Science Class Note===\n"
    content += file.read() + "\n"
with open("math.note.txt", "r") as file:
    content += "\n===Math Class Note===\n"
    content += file.read() + "\n"
with open("all_class_notes.txt", "w") as output_file:
    output_file.write(content)
print("saved merged content to all_class_notes.txt")
print()

print("=== Deleting Files ===")
if os.path.exists("all_class_notes.txt"):
    os.remove("all_class_notes.txt")
    print("Deleted all_class_notes.txt")
else:
    print("all_class_notes.txt does not exist. Nothing to delete.")