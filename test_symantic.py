from app.graph.vector_store import load_documents
from app.graph.chunking import split_documents
from app.graph.vector_store import symantic_search
from app.graph.vector_store import retrieve_document
from app.graph.node import retrieve_knowedge

# result = retrieve_document("outlook not working?","vpn",3)
# print(result)
# # doc = load_documents()
# # chunk = split_documents(doc)

# # print(len(doc),len(chunk))

# # print(result)
# for doc, score in result:
#     print("doc :", doc.metadata['source'])
#     print("score :", score)
#     print("-- :",doc.metadata["category"])
#     # print("page_content :", doc.page_content)

result = retrieve_document("outlook not working?","vpn",3)
print(result)
    