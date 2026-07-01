configfile: "config.yaml"

rule all:
    input:
        "outputs/adjacency_list.fastg"

rule build_adjacency_list:
    input:
        config["kmers_file"]
    output:
        "outputs/adjacency_list.txt"
    shell:
        "python de_bruijn_scripts/build_adjacency_list.py {input} {output}"

rule create_fastg:
    input:
        "outputs/adjacency_list.txt"    
    output:
        "outputs/adjacency_list.fastg"
    shell:
        "python de_bruijn_scripts/adjacency_to_fastg.py {input} {output}"




