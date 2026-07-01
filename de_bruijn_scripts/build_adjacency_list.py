import sys
import collections
from collections import defaultdict

path = "/Users/jackcleary/Downloads/dataset2_wading_through_the_reads_100.txt"

# Clean the raw data first

def clean_kmers(file_path):
    kmer_dict = defaultdict(list)
    with open(file_path,'r') as f:
        for lines in f:
            kmer = lines.strip().upper()
            if not kmer:
                continue
            prefix = kmer[:-1] # skips last letter
            suffix = kmer[1:] # skips first letter
            kmer_dict[prefix].append(suffix)

    return kmer_dict


# Flatten the dictionary to build the edges for the de Bruijn Graph

def edge_builder(k_dict):
    edges = set()
    for prefix,suffixes in k_dict.items():
        for suffix in suffixes:
            edges.add((prefix, suffix))
    sorted_edges = sorted(edges)
    return sorted_edges

# Create an output of the kmer edges in txt format


def write_txt(k_edges, output_path):
    with open(output_path,"w") as output:
        for prefix, suffix in k_edges:
            output.write(f"({prefix},{suffix})\n")



# Function to run script in system's terminal

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python build_adjacency_list.py <kmers_file> <output_file>")
        sys.exit(1)
    print("Creating kmer dictionary...")
    edges = clean_kmers(sys.argv[1])
    print("Building adjacency list...")
    sorted_edges = edge_builder(edges)
    print("Writing adjacency list output...")
    write_txt(sorted_edges, sys.argv[2])


