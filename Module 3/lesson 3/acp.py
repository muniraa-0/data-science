import os


file1 = "coding_notes.txt"
file2 = "history_notes.txt"
merged_file = "study_notes.txt"


with open(file1, "w") as file:
    file.write("Coding Notes\n")
    file.write("Topic: Python Programming\n")
    file.write("Python is a popular programming language.\n")
    file.write("Variables are used to store data.\n")
    file.write("Loops help repeat instructions.\n")


with open(file2, "w") as file:
    file.write("History Notes\n")
    file.write("Topic: Ancient History\n")
    file.write("History teaches us about the past.\n")
    file.write("Ancient civilizations built great monuments.\n")
    file.write("The Egyptians built the pyramids.\n")

print("Two subject notes files created successfully!")


for filename in [file1, file2]:
    try:
        with open(filename, "r") as file:
            content = file.read()

        words = content.split()

        print("\nFile:", filename)
        print(content)
        print("Total words:", len(words))

    except FileNotFoundError:
        print(filename, "was not found.")


if os.path.exists(merged_file):
    print("\nMerged file already exists.")
    os.remove(merged_file)
    print("Old merged file removed.")
else:
    print("\nNo previous merged file found.")


with open(merged_file, "w") as output_file:
    for filename in [file1, file2]:
        try:
            with open(filename, "r") as input_file:
                content = input_file.read()

            output_file.write(content)
            output_file.write("\n")

        except FileNotFoundError:
            print(filename, "was not found.")

print("\nAll notes merged successfully!")


with open(merged_file, "r") as file:
    final_notes = file.read()

print("\n========== ORGANIZED STUDY NOTES ==========")
print(final_notes)
print("===========================================")

print("\nStudy Notes Organizer completed successfully!")
