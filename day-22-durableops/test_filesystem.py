from backend.tools.filesystem_tool import FileSystemTool


fs = FileSystemTool()


print("\n1. LISTING PROJECT FILES")

for file in fs.list_files():
    print(file)


print("\n2. READING main.py")

content = fs.read_file("main.py")

print(content)


print("\n3. CHECKING FILE EXISTENCE")

print(
    "main.py exists:",
    fs.file_exists("main.py")
)


print("\n4. CREATING A NEW FILE")

result = fs.write_file(
    "deployment_report.md",
    "# Deployment Report\n\nProject inspection completed."
)

print(result)


print("\n5. VERIFYING CREATED FILE")

print(
    fs.read_file("deployment_report.md")
)


print("\n6. TESTING SECURITY")

try:

    fs.read_file("../../.env")

except PermissionError as error:

    print("Security check passed:", error)