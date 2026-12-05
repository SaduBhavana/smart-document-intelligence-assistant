import pymupdf
def pdf_process(filename):
    #open file
    file=pymupdf.open(filename);
    #2. Create an empty string to store extracted text
    text=''
    #3. Loop through every page
    for page in file:
        text+=page.get_text().strip()+"\n"
    file.close()
    return chunks(text)


def chunks(text):
    sentences=text.split(".")
    chunk=[]
    clean_sentences=[]
    for sentence in sentences:
        clean_sentences.append(sentence.strip())
    chunk_size = 3
    overlap = 1
    step = chunk_size - overlap
    for i in range(0,len(clean_sentences),step):
        chunk.append(" ".join(clean_sentences[i:i+chunk_size]))
    return chunk

