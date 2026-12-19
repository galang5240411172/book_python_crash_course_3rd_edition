# create variable that house a file name with extensions

filename = "python_notes.txt"

# use removesuffix methods to remove the file extensions
print(f"{filename.removesuffix(".txt")}")

# use removepreffix methods to remove
print(f"{filename.removeprefix("python_notes")}")