import os
import urllib.parse

# Directory structure
directories = [
    "Client Systems",
    "Server Systems",
    "Shared",
    "Utility & Miscellaneous",
    "World & Scene Management"
]

# Output file
output_file = "home.md"

def generate_home_page():
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# Wiki Home Page 🏡\n\n")
        f.write("Welcome to the project wiki! Here you'll find an overview of the documentation and links to all the files organized by category.\n\n")
        f.write("---\n")
        
        # Process each directory
        for directory in directories:
            process_directory(directory, f)

    print("Home page generated successfully!")

def process_directory(directory, file_handle):
    print(f"Processing directory: {directory}")

    # Check if directory exists
    if not os.path.exists(directory):
        print(f"Warning: Directory '{directory}' does not exist!")
        return

    file_handle.write(f"## {directory}\n\n")

    # Walk through the directory and process markdown files
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".md") and file.lower() != "home.md":
                file_path = os.path.join(root, file)
                clean_file_name = file.replace('-Tutorial', '')
                
                # Renaming the file by stripping '-Tutorial'
                new_file_path = os.path.join(root, clean_file_name)
                if new_file_path != file_path:
                    os.rename(file_path, new_file_path)
                    print(f"Renamed '{file_path}' to '{new_file_path}'")

                relative_path = os.path.relpath(new_file_path, start=os.getcwd()).replace("\\", "/")
                
                # URL encode the relative path
                encoded_path = urllib.parse.quote(relative_path)

                # Write markdown link to the file
                file_handle.write(f"- [{clean_file_name}]({encoded_path})\n")

if __name__ == "__main__":
    generate_home_page()
