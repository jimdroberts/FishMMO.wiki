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
            process_directory(directory, f, 0)

    print("Home page generated successfully!")

def process_directory(directory, file_handle, depth):
    print(f"Processing directory: {directory}")

    # Check if directory exists
    if not os.path.exists(directory):
        print(f"Warning: Directory '{directory}' does not exist!")
        return

    # Add a category title for each directory
    file_handle.write(f"{'  ' * depth}## {directory}\n\n")

    # Walk through the directory and process markdown files
    for root, dirs, files in os.walk(directory):
        # This will add subdirectories under the parent directory heading
        # Calculate the depth of the subdirectories and generate a proper indentation
        relative_path = os.path.relpath(root, directory)
        subdirectory_depth = relative_path.count(os.sep)

        for file in files:
            if file.endswith(".md") and file.lower() != "home.md":
                file_path = os.path.join(root, file)
                clean_file_name = file.replace('-Tutorial', '')  # Strip '-Tutorial' from filename
                
                # Rename the file by stripping '-Tutorial' if necessary
                new_file_path = os.path.join(root, clean_file_name)
                if new_file_path != file_path:
                    os.rename(file_path, new_file_path)
                    print(f"Renamed '{file_path}' to '{new_file_path}'")

                # Generate the GitHub wiki URL (with just the filename)
                clean_name_without_extension = os.path.splitext(clean_file_name)[0]  # Remove the '.md' extension
                wiki_url = f"https://github.com/{github_username}/{repository_name}/wiki/{clean_name_without_extension}"

                # Write markdown link to the file (GitHub Wiki formatted link)
                file_handle.write(f"{'  ' * (depth + subdirectory_depth)}- [{clean_name_without_extension}]({wiki_url})\n")

if __name__ == "__main__":
    generate_home_page()
