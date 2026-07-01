
# First strip and split the prefix, suffix pairs and parse the txt file to obtain source/target pairs

import sys
import io
from collections import defaultdict


def adjacency_parser(file):
    clean_edges = []
    with open(file) as adj_list:
        for line in adj_list:
            line = line.strip()
            if not line:
                continue
            line = line.strip('()') # removes the parentheses from each pair
            source, target = line.split(',')
            clean_edges.append((source,target))
    return clean_edges


# Build the values that will be stored in the fastg output file

def build_db_graph(edges):
    nodes = set()
    adjacency = defaultdict(list)
    for source, target in edges:
        nodes.add(source)
        nodes.add(target)
        adjacency[source].append(target) # This builds a dictionary of our source and target tuples from clean_edges
        return sorted(nodes), adjacency

# Create the output file with our nodes and adjacency dictionary

def write_fastg(nodes,adjacency,output_file):
    node_ids = {node: i+1 for i,node in enumerate(nodes)} # Gives an id to each node starting at 1
    seq_length = len(nodes[0])

    with open(output_file, "w") as output:
        for node in nodes:
            id = node_ids[node] # returns the id
            header = f"EDGE_{id}_length_{seq_length}_cov_1"

            neighbors = adjacency.get(node,[])
            if neighbors:
                neighbor_string = ','.join(f"EDGE_{node_ids[n]}_length_{seq_length}_cov_1" for n in neighbors
)
                output.write(f">{header}:{neighbor_string};\n")
            else:
                output.write(f">{header};\n")

            output.write(f"{node}\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python adjacency_to_fastg.py <adjacency_list.txt> <output_file>")
        sys.exit(1)
    print("Parsing adjacency list...")
    clean_edges = adjacency_parser(sys.argv[1])
    print("Building nodes...")
    nodes, adjacency = build_db_graph(clean_edges)
    print("Writing fastg file...")
    write_fastg(nodes,adjacency,sys.argv[2])
    print("adjacency_list.fastg has been written")




