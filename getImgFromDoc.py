import aspose.words as aw
import os

# Путь к вашему Word-документу
file_path = "./document.docx"

# Папка для изображений
output_dir = "images"

# Создаём папку, если её нет
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Работа с документом
doc = aw.Document(file_path)
shapes = doc.get_child_nodes(aw.NodeType.SHAPE, True)

imageIndex = 0

for shape in shapes:
    shape = shape.as_shape()
    if shape.has_image:
        ext = aw.FileFormatUtil.image_type_to_extension(shape.image_data.image_type)
        # Сохраняем в images/
        save_path = os.path.join(output_dir, f"Image_{imageIndex}.{ext}")
        shape.image_data.save(save_path)
        imageIndex += 1

print(f"Извлечено изображений: {imageIndex}")
