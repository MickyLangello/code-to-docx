import os
from docx import Document
from copy import deepcopy

def append_doc(source, target):
    for element in source.element.body:
        target.element.body.append(deepcopy(element))

def merge_docx_files(docx_files, output_file):
    if not docx_files:
        print("Нет файлов для объединения.")
        return
    
    merged_doc = Document(docx_files[0])
    
    for f in docx_files[1:]:
        sub_doc = Document(f)
        append_doc(sub_doc, merged_doc)
    
    merged_doc.save(output_file)
    print(f"Общий документ сохранен как {output_file}")

def main():
    docs_dir = "generatedDocs"
    
    if not os.path.exists(docs_dir):
        print(f"Папка {docs_dir} не найдена.")
        return
    
    docx_files = [os.path.join(docs_dir, f) for f in os.listdir(docs_dir) if f.lower().endswith('.docx')]
    docx_files.sort()
    
    if not docx_files:
        print("В указанной папке нет файлов .docx для объединения.")
        return
    
    output_file = "merged.docx"
    merge_docx_files(docx_files, output_file)

if __name__ == "__main__":
    main()
