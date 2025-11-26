graph = {
    'shop':{'a':2,'b':4},
    'a':{'b':1,'c':7},
    'b':{'c':3},
    'c':{'customer':2}
}

distance = {'shop': 0 , 'a':999, 'b':999,
'c':999, 'customer':999

}

for _ in range(len(graph)):
    for u in graph:
        for v in graph[u]:
            if distance[v] > distance[u] + graph[u][v]:
                distance[v] = distance[u] + graph[u][v]

print("shortest distance is",distance['customer'])
