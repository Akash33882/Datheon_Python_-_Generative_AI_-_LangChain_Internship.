
from file_tool import read_local_file


# Test 1: Read an approved file
print("========== TEST 1 ==========")

result = read_local_file.invoke({
    "filename": "python_notes.txt"
})

print(result)


# Test 2: Try accessing a forbidden path
print("\n========== TEST 2 ==========")

result = read_local_file.invoke({
    "filename": "../.env"
})

print(result)


# Test 3: Try reading a missing file
print("\n========== TEST 3 ==========")

result = read_local_file.invoke({
    "filename": "missing.txt"
})

print(result)


# Test 4: Try an unsupported file type
print("\n========== TEST 4 ==========")

result = read_local_file.invoke({
    "filename": "program.py"
})

print(result)
