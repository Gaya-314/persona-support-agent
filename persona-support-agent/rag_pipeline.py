from pathlib import Path

def retrieve_context(query):

    docs = []

    for file in Path("data").glob("*.txt"):

        content = open(file, encoding="utf-8").read()

        for word in query.lower().split():

            if word in content.lower():

                docs.append({
                    "source": file.name,
                    "content": content
                })

                break

    return docs