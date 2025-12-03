# adding nodes to list
def add_nodes(v):
    if v in graph:
        print(v,'already present')
    else:
        graph[v]=[]
def add_edges(v1,v2):
    if v1 not in graph:
        print(v1,"not present")
    elif v2 not in graph:
        print(v2,"not present")
    else:
        graph[v1].append(v2)
        graph[v2].append(v1)


graph={}
add_nodes('A')
add_nodes('B')
add_nodes('C')
add_edges('A','B')
print(graph)