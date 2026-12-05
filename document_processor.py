def document_processor(filename):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    if not content.strip():
        raise ValueError("Document is empty")

    return content

