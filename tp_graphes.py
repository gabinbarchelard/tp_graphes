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

print(number_vertices(G) == 6
and number_vertices(g2ref) == 6
and number_vertices(g3ref) == 7)


### exercice 3 : 
def reachables(graph, s):       #en partant de s
    visites = set()     #un dico sans les values, que les clés d'entrée. #
    a_visiter = {s}         #set encore 
    while a_visiter :            #tant que non vide ie while len >0 : 
        sommet = a_visiter.pop()        #on l'enlève et on le store : il n'est plus à visiter
        visites.add(sommet)
        for voisin in graph[sommet] :        #vérifier ici
            if voisin not in visites :
                a_visiter.add(voisin)
    return visites


G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'}),
]

# on vérifie pour chacun qu'on
# obtient bien le résultat attendu
for (vertex, expected_reachables) in G_expected_reachables:
    computed = reachables(G, vertex)
    if computed != expected_reachables:
        print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
    else:
        print(f"OK since {vertex} → {computed}")


import math 

def shortest_distance(graph, v1, v2):
    if v1 == v2:
        return 0

    visited = {v1: 0}
    while True:
        edges = set()
        for s, adj in graph.items():
            if s not in visited:
                continue
            for d, w in adj.items():
                if d not in visited:
                    edges.add((s, d, w))

        if not edges:
            return None

        # là on va cherche l'arrête qui minimise marque(s)+ w
        shortest_length = math.inf              ### AHHHH comment on fait l'infini ?
        shortest_vertex = None
        for s, d, w in edges:
            length = visited[s] + w
            if length < shortest_length:        #on fait la compet comme dans la vidéo
                shortest_length = length
                shortest_vertex = d

        # on marque le sommet correspondant
        visited[shortest_vertex] = shortest_length

        #si c'est là qu'on va c'est banger
        if shortest_vertex == v2:
            return shortest_length



# vérifiez que G est bien toujours notre graphe de référence
print(f"G vaut {G}")

# doit renvoyer True

print(shortest_distance(G, 'a', 'f') == 23)

print(shortest_distance(G, 'a', 'e') == 20)

print(shortest_distance(G, 'c', 'b') is None)