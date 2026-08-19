from langchain_community.document_loaders import PyPDFLoader


def pypdfloader(path:str = r'/C:/Users/venky/OneDrive/Desktop/langchain_demo.pdf'):
    loader=PyPDFLoader(path)
    docs=loader.load()
    print('sucessfully converted into the documents')
    if isinstance(docs, list) and len(docs) > 0:
        print(f'Number of documents: {len(docs)}')
        print(f'Document content sample:\n{docs[0].page_content[0:100]}')
    else:
        print(f'Document content sample:\n{str(docs)[:500]}')
        
    return docs





if __name__== '__main__':
    pypdfloader()