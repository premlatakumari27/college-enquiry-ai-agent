from graph import graph

while True:
    query = input("Enter your enquiry: ")

    if query.lower() == "exit":
        break

    result = graph.invoke({
        "query": query,
        "intent": "",
        "answer": ""
    })

    print("\nAnswer:")
    print(result["answer"])