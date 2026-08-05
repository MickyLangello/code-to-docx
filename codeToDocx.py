import os
from tkinter import Tk, filedialog
from docx import Document
from docx.shared import Pt
import fnmatch

EXCLUDE_DIRS = ['node_modules', '.git', '.idea', '.vscode', 'dist', 'venv', 'vite',
                '__pycache__', 'target', '.npm', '.mvn', 'licence', 'logs', 'META-INF',
                'obfuscation', 'postresql-schema', 'build', 'static', 'test', 'fonts' ,'icons']
EXCLUDE_FILES = ['*.env', '*.pyc', '*.log', '*.tmp', '*.jar', '.gitignore', '*.txt', '*README*',
                 '*.md', '*.json', 'Dockerfile', '*.prettier', '*.prettierrc', '*.yml', '*.yaml',
                 'mvnw', '*.properties', '*.xml', '*.cmd', '.babelrc', '.editorconfig', '*.pem',
                 '.eslintignore', '.eslintrc.js', '.gitmodules', '.postcssrc.js', '*.sh', '*.ico',
                 '*.png', '*.webp', '*svg']

# EXCLUDE_DIRS = []
# EXCLUDE_FILES = []

def is_excluded(path, root):
    rel_path = os.path.relpath(path, root)
    parts = rel_path.split(os.sep)
    
    for part in parts[:-1]:
        if part in EXCLUDE_DIRS:
            return True
    
    filename = os.path.basename(path)
    for pattern in EXCLUDE_FILES:
        if fnmatch.fnmatch(filename, pattern):
            return True
    
    return False

def add_file_to_doc(doc, file_path, root_dir):
    rel_path = os.path.relpath(file_path, root_dir)
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except UnicodeDecodeError:
        content = "Не удалось прочитать файл."

    table = doc.add_table(rows=2, cols=1)
    table.style = 'Table Grid'

    hdr_cell = table.rows[0].cells[0]
    hdr_cell.text = rel_path
    for paragraph in hdr_cell.paragraphs:
        for run in paragraph.runs:
            run.font.size = Pt(12)
            run.bold = True

    content_cell = table.rows[1].cells[0]
    content_cell.text = content
    for paragraph in content_cell.paragraphs:
        for run in paragraph.runs:
            run.font.name = 'Courier New'
            run.font.size = Pt(10)
    
    doc.add_paragraph()

def get_initial_dir():
    last_dir_file = '.last_project_dir'
    if os.path.exists(last_dir_file):
        with open(last_dir_file, 'r') as f:
            last_project_dir = f.read().strip()
            if last_project_dir and os.path.exists(last_project_dir):
                return os.path.dirname(last_project_dir)
    return os.getcwd()

def save_last_project_dir(project_dir):
    with open('.last_project_dir', 'w') as f:
        f.write(project_dir)

def main():
    root = Tk()
    root.withdraw()

    print("Откроется диалоговое окно. Выберите папку с проектом.")
    initial_dir = get_initial_dir()
    project_dir = filedialog.askdirectory(title="Code To Docx", initialdir=initial_dir)
    if not project_dir:
        print("Папка не выбрана. Завершение работы.")
        return

    save_last_project_dir(project_dir)

    project_name = os.path.basename(project_dir)
    doc = Document()
    doc.add_heading(f'Код проекта: {project_name}', level=1)

    for dirpath, dirnames, filenames in os.walk(project_dir):
        dirnames[:] = [d for d in dirnames if not is_excluded(os.path.join(dirpath, d), project_dir)]
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            if not is_excluded(file_path, project_dir):
                add_file_to_doc(doc, file_path, project_dir)

    output_dir = "generatedDocs"
    os.makedirs(output_dir, exist_ok=True)

    doc_name = os.path.join(output_dir, f"{project_name}.docx")
    doc.save(doc_name)
    print(f"Документ сохранен как {doc_name}")

if __name__ == "__main__":
    main()
