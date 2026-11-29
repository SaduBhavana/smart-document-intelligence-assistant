import document_processor
from pdf_processor import pdf_process
print("Welcome to Smart Document Intelligence Assistant!")
doc_name=input("Enter document name: ")
question=input("Enter your question: ")
print("Document: ",doc_name)
print("Question: ", question)
try:
    #print(document_processor.document_processor(doc_name))
    print(pdf_process(doc_name))
except FileNotFoundError:
    print("Document doesnt exist. Please upload valid document")
except Exception as e:
    print(e)