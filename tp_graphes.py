### exercice 1 : 
def parse_graph(name : str):
    graph = {}
    with open(name, 'r') as f:
        for line in f:             
            source, destination, poids = line.strip().split(',')       #f itérable finalement
            if source not in graph:         #besoin de préciser ou ça créée directeemnt ?
                graph[source] = {}
            if destination not in graph:        #idem 
                graph[destination] = {}         
            graph[source][destination] = int(poids)
    return graph


G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    'f' : {},
}

# vérifications exercice 1 : 
print(parse_graph("data/graph.csv"))        #il faut print un return pour que ça affiche !! 
print(parse_graph("data/graph.csv") == G)

import json

with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
print(g2ref == parse_graph("data/graph-2.csv"))

with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
print(g3ref == parse_graph("data/graph-3.csv"))


### exercice 2 : 
def number_vertices(graph):
    return len(graph)       #lol proba 0 que ce soit ça, sinon keys ou values 

# vérifications exercice 2 : 

print(   number_vertices(G) == 6
and number_vertices(g2ref) == 6
and number_vertices(g3ref) == 7)


### exercice 3 : 





