from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size = 500, chunk_overlap = 50)
    print("in split_doc fun")
    chunk = splitter.split_documents(documents)

    return chunk