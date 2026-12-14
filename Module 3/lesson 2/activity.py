n = int(input("How many characters you want to preview? ->"))
file = open("class_note.txt", "r")
print(file.read(n))
file.close()

file = open("class_note.txt", "r")
lines = file.readlines()
file.close()
print("total lines ->", len(lines))
for i in range(len(lines)):
    print("line", i + 1, "->", lines[i].strip())

word = input("Filtering the lines with the word ->")
file = open("class_note.txt", "r")
for line in file:
    if line.startswith(word):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()

file = open("class_note.txt", "r")
lines = file.readlines()
file.close()
output_file = open("filtered_class_note.txt", "w")
for i in range(0, len(lines),2):
    output_file.write(lines[i])
output_file.close()