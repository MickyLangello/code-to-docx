import os
import fnmatch

EXCLUDE_DIRS = ['node_modules', '.git', '.idea', '.vscode', 'dist', 'venv', 'vite',
                '__pycache__', 'target', '.npm', '.mvn', 'licence', 'logs', 'META-INF',
                'obfuscation', 'postresql-schema']
EXCLUDE_FILES = ['*.env', '*.pyc', '*.log', '*.tmp', '*.jar', '.gitignore', '*.txt', '*README*',
                 '*.md', '*.json', 'Dockerfile', '*.prettier*', '*.yml', '*.yaml', '*.ico',
                 'mvnw', '*.properties', '*.xml', '*.cmd']

PROJECT_DIR = r'C:/connector/core' 

def is_excluded_dir(dirname):
    return dirname in EXCLUDE_DIRS

def is_excluded_file(filename):
    for pattern in EXCLUDE_FILES:
        if fnmatch.fnmatch(filename, pattern):
            return True
    return False

def print_tree_structure(root_dir):
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if not is_excluded_dir(d)]
        level = os.path.relpath(root, root_dir).count(os.sep)
        indent = '    ' * level
        print(f"{indent}{os.path.basename(root)}/")
        subindent = '    ' * (level + 1)
        for file in files:
            if not is_excluded_file(file):
                print(f"{subindent}{file}")

def main():
    if not os.path.isdir(PROJECT_DIR):
        print(f"Указанная директория не существует: {PROJECT_DIR}")
        return
    print("Структура файлов (с учетом исключающих фильтров):")
    print_tree_structure(PROJECT_DIR)

if __name__ == "__main__":
    main()
