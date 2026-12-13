# File Handeling:
    # File heandeling lets your programs read from and write to
    # files on disk.
    # Python provides built in tools for this, with no imports 
    # needed for the basics.


# Opening and closing files:
    # The core function is 'open(filename, mode, encoding=..)'

# Example:

# Reading:
# f = open("./folder/example.txt", "r", encoding="utf-8")
# content = f.read()
# print(content)
# f.close()

# famous modes:
    # r => Read(default). Error if file doesnt exists.
    # w => write. creates the file, overwrites if existing file.
    # a => append. Creates the file if missing, adds to the end.
    # x => Exclusive create, Error if file already exists.
    # r+ => Read and Write (file must exist)
    # w+ => write and read (overwrites)
    # a+ => append and read

# The 'with' Statement (Best Practice)
    # with closes the file automatically, even if an error occurs

# with open("./folder/example.txt", "r", encoding="utf-8") as f:
#     data = f.read()
# print(data)


# Reading files:

# Read the entire file as one string
# with open("./folder/example.txt") as f:
#     print(f.read())

# Read a limited number of characters
# with open("./folder/example.txt") as f:
#     print(f.read(10))

# Read one line at a time
# with open("./folder/example.txt") as f:
#     print(f.readline())
#     print(f.readline())
#     print(f.readline())

# read all lines into a list:
# with open("./folder/example.txt") as f:
#     lines = f.readlines()
#     print(lines)

# Best for large files: iterate line by line (memory efficient)
# with open("./folder/example.txt") as f:
#     for line in f:
#         print(line.strip())


#---------------------------------------
# Writing Files :

# overwrite
# with open("./folder/example.txt", "w") as f:
#     f.write("hello, World!\n")
#     f.write("Dear Developers!\n")

# Writing multiple lines at ones
# lines = ["apple\n", "banana\n", "cherry\n"]
# with open("./folder/demo.txt", "w") as f:
#     f.writelines(lines)


# Append without errasing:
# with open("./folder/example.txt", "a") as f:
#     f.write("Appended Line\n")

# Using print to write to a file
# with open("./folder/log.txt", "w") as f:
#     print("Logged message", file=f)


# File Pointer: tell() and seek()
    # The file pointer tracks your current position in file

# with open("./folder/example.txt", "r") as f:
#     print(f.tell())
#     f.read(4)
#     print(f.tell())
#     f.seek(0)
#     print(f.read(4))

# Encoding:

# with open("./folder/hindi.txt", "w", encoding="utf-8") as f:
#     f.write("क्या हाल है?")

# with open("./folder/telugu.txt", "w", encoding="utf-8") as f:
#     f.write("మళ్ళీ కలుద్దాం")

# Pathlib:
    # it is a cleaner than string based paths and works across
    # windows, macOS and Linux

from pathlib import Path

# p = Path("./folder2") / "report.txt"
# p.parent.mkdir(parents=True, exist_ok=True)
# p.write_text("Quarterly Report", encoding="utf-8")
# print(p.read_text(encoding="utf-8"))

# print(p.exists())
# print(p.is_file())
# print(p.name)
# print(p.stem)
# print(p.suffix)
# print(p.parent)
# print(p.resolve())

# os and shutil modules
import os
import shutil

# os module
# print(os.getcwd())
# os.mkdir("folder3")
# os.makedirs("folder4/folder41/folder42", exist_ok=True)
# print(os.listdir("."))
# print(os.rename("folder", "folder1"))

# os.remove("./folder1/example.txt")
# os.rmdir("./folder4/folder41/folder42")
# os.rmdir("./folder4/folder41")
# os.rmdir("./folder4")


# shutil:
# shutil.copy("./folder1/demo.txt", "./folder2/demo.txt")
# shutil.copytree("./folder1", "./folder2/fff")
# shutil.move("./folder2/fff/demo.txt", "./folder2")
# shutil.rmtree("./folder2")


# csv files:

import csv

rows = [
    ["Name", "Age", "Salary", "City"],
    ["Ajay", 23, 45000, "Hyderabad"],
    ["Kiran", 44, 65000, "Secunderabad"]
]

# Writing:
# with open("./folder1/people.csv", "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerows(rows)

# Reading:
with open("./folder1/people.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)


