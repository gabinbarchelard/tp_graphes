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


print(parse_graph("data/graph.csv"))        #il faut print un return pour que ça affiche !! 





