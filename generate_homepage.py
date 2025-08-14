import os

def generate_wiki_home(directory, repo_url):
    # Initialize the home.md content
    home_md_content = "# Wiki Home\n\nThis is the home page for the wiki. Below are the links to all available pages:\n\n"
    
    # Get the base URL for the GitHub wiki
    base_wiki_url = f"{repo_url}/wiki/"

    # Walk through all subdirectories and files in the given directory
    for root, dirs, files in os.walk(directory):
        for file in files:
            # Check if the file is a Markdown file
            if file.endswith('.md'):
                # Get the relative path of the file and create a proper link for GitHub Wiki
                file_path = os.path.relpath(os.path.join(root, file), directory)
                link = file_path.replace(os.sep, '/')
                
                # Remove the .md extension from the file name
                link_without_md = link[:-3] if link.endswith('.md') else link
                
                # Create the full GitHub wiki URL
                wiki_link = base_wiki_url + link_without_md
                
                # Add a markdown link to the home.md content
                home_md_content += f"- [{link_without_md}]({wiki_link})\n"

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
