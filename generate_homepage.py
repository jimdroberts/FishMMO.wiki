import os
from collections import defaultdict

def generate_wiki_home(directory, repo_url):
    # Initialize the home.md content
    home_md_content = "# Wiki Home\n\nThis is the home page for the wiki. Below are the links to all available pages, categorized by directories:\n\n"
    
    # Get the base URL for the GitHub wiki
    base_wiki_url = f"{repo_url}/wiki/"

    # Dictionary to hold lists of file names, categorized by their parent directories
    categorized_links = defaultdict(list)

    # Walk through all subdirectories and files in the given directory
    for root, dirs, files in os.walk(directory):
        for file in files:
            # Check if the file is a Markdown file
            if file.endswith('.md'):
                # Get the relative path of the file and strip off the .md extension
                file_name = os.path.splitext(file)[0]
                # Get the directory of the file relative to the base directory
                relative_dir = os.path.relpath(root, directory)
                
                # If the file is in a subdirectory, add it to that directory's category
                if relative_dir == ".":
                    category = "No Category"
                else:
                    category = relative_dir.replace(os.sep, '/')
                
                # Create the full GitHub wiki URL (using just the file name)
                wiki_link = base_wiki_url + file_name
                
                # Add the file to the appropriate category
                categorized_links[category].append((file_name, wiki_link))
    
    # Add categorized links to the markdown content
    for category, links in categorized_links.items():
        # Add a category heading
        home_md_content += f"## {category}\n\n"
        for file_name, wiki_link in links:
            home_md_content += f"- [{file_name}]({wiki_link})\n"
        home_md_content += "\n"  # Add a line break after each category section

    # Write the content to home.md
    home_md_path = os.path.join(directory, "home.md")
    with open(home_md_path, 'w', encoding='utf-8') as f:
        f.write(home_md_content)
    
    print(f"home.md generated at {home_md_path}")

if __name__ == "__main__":
    # Get the current working directory
    current_directory = os.getcwd()

    # Set your GitHub repository URL (e.g., https://github.com/user/repository)
    repo_url = "https://github.com/jimdroberts/FishMMO"  # Change this to your actual repo URL
    
    # Generate the home.md for the GitHub Wiki
    generate_wiki_home(current_directory, repo_url)
