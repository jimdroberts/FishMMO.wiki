import os

# Your GitHub username and repository name
github_username = "jimdroberts"  # Replace with your GitHub username
repository_name = "FishMMO"     # Replace with your repository name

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
            process_directory(directory, f, 2)  # Start with depth = 2 for first-level headers

    print("Home page generated successfully!")

def process_directory(directory, file_handle, depth):
    print(f"Processing directory: {directory}")

    # Check if directory exists
    if not os.path.exists(directory):
        print(f"Warning: Directory '{directory}' does not exist!")
        return

    # Write the main directory header (for top-level directories)
    file_handle.write(f"{'  ' * depth}## {directory}\n\n")

    # Process files and subdirectories inside the main directory
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)

        if os.path.isdir(item_path):
            # Process subdirectories recursively (increasing depth)
            process_directory(item_path, file_handle, depth + 1)
        elif item.endswith(".md") and item.lower() != "home.md":
            # Process markdown files
            process_markdown_file(item, item_path, file_handle, depth + 1)

def process_markdown_file(file_name, file_path, file_handle, depth):
    # Strip '-Tutorial' from filename if it exists
    clean_file_name = file_name.replace('-Tutorial', '')

    # Rename the file by stripping '-Tutorial' if necessary
    new_file_path = os.path.join(os.path.dirname(file_path), clean_file_name)
    if new_file_path != file_path:
        os.rename(file_path, new_file_path)
        print(f"Renamed '{file_path}' to '{new_file_path}'")

    # Generate the GitHub wiki URL (with just the filename)
    clean_name_without_extension = os.path.splitext(clean_file_name)[0]  # Remove the '.md' extension
    wiki_url = f"https://github.com/{github_username}/{repository_name}/wiki/{clean_name_without_extension}"

    # Write markdown link to the file (GitHub Wiki formatted link)
    file_handle.write(f"{'  ' * depth}- [{clean_name_without_extension}]({wiki_url})\n")

if __name__ == "__main__":
    generate_home_page()
