import os
from tkinter import Tk, filedialog
import datetime

# Configuration for excluding specific directories and file types
EXCLUDE_DIRS = ['node_modules', '.git', '.idea', '.vscode', 'dist', 'venv', 'vite',
                '__pycache__', 'target', '.npm', '.mvn', 'licence', 'logs', 'META-INF',
                'obfuscation', 'postresql-schema']
EXCLUDE_FILES = ['*.env', '*.pyc', '*.log', '*.tmp', '*.jar', '.gitignore', '*.txt', '*README*',
                 '*.md', '*.json', 'Dockerfile', '*.prettier*', '*.yml', '*.yaml', '*.ico',
                 'mvnw', '*.properties', '*.xml', '*.cmd']

# EXCLUDE_DIRS = []
# EXCLUDE_FILES = []

def is_excluded(path, root):
    """Determine if a path should be excluded based on exclusion rules."""
    rel_path = os.path.relpath(path, root)
    parts = rel_path.split(os.sep)
    
    # Check if any part of the path matches excluded directories
    for part in parts:
        if part in EXCLUDE_DIRS:
            return True
        if any(part.endswith(ext[1:]) for ext in EXCLUDE_FILES if ext.startswith('*')):
            return True
        if part in [f for f in EXCLUDE_FILES if not f.startswith('*')]:
            return True
    return False

def write_file_to_txt(output_file, file_path, root_dir):
    """Write file content to output text file with appropriate formatting."""
    rel_path = os.path.relpath(file_path, root_dir)
    
    # Create a separator line with equal signs
    separator = "=" * 80
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except UnicodeDecodeError:
        content = "Unable to read file due to encoding issues."
    
    output_file.write(f"{separator}\n")
    output_file.write(f"FILE: {rel_path}\n")
    output_file.write(f"{separator}\n\n")
    output_file.write(content)
    output_file.write("\n\n")

def get_initial_dir():
    """Get the initial directory from saved preference or use current directory."""
    last_dir_file = '.last_project_dir'
    if os.path.exists(last_dir_file):
        with open(last_dir_file, 'r') as f:
            last_project_dir = f.read().strip()
            if last_project_dir and os.path.exists(last_project_dir):
                return os.path.dirname(last_project_dir)
    return os.getcwd()

def save_last_project_dir(project_dir):
    """Save the last used project directory for future use."""
    with open('.last_project_dir', 'w') as f:
        f.write(project_dir)

def main():
    """Main function to process project files and create text output."""
    # Initialize Tkinter and hide the main window
    root = Tk()
    root.withdraw()

    print("Select project folder in the dialog window.")
    initial_dir = get_initial_dir()
    project_dir = filedialog.askdirectory(title="Code To TXT", initialdir=initial_dir)
    
    if not project_dir:
        print("No folder selected. Exiting.")
        return

    save_last_project_dir(project_dir)

    # Get project name from the directory path
    project_name = os.path.basename(project_dir)
    
    # Create output directory
    output_dir = "generatedTxt"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate timestamp for the filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    txt_name = os.path.join(output_dir, f"{project_name}_{timestamp}.txt")
    
    # Open the output file
    with open(txt_name, 'w', encoding='utf-8') as output_file:
        # Write header information
        output_file.write(f"PROJECT CODE: {project_name}\n")
        output_file.write(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        output_file.write("=" * 80 + "\n\n")
        
        # Counter for included files
        file_count = 0
        
        # Walk through directory structure
        for dirpath, dirnames, filenames in os.walk(project_dir):
            # Filter out excluded directories
            dirnames[:] = [d for d in dirnames if not is_excluded(os.path.join(dirpath, d), project_dir)]
            
            # Process each file
            for filename in filenames:
                file_path = os.path.join(dirpath, filename)
                if not is_excluded(file_path, project_dir):
                    write_file_to_txt(output_file, file_path, project_dir)
                    file_count += 1
    
    print(f"Document saved as {txt_name}")
    print(f"Total files processed: {file_count}")

if __name__ == "__main__":
    main()