# De Bruijn Graph Generation

## Background:
This repository contains the necessary python scrips and Snakefile to generate a de Bruijn graph from a txt file containing k-mers from sequenced reads. The kmers are first converted into an adjacency list (tuples of two (k-1)mers), and then converted into FASRG format for graph construction via the Bandage software. The scripts are automated through a Snakefile, which is also located in the repository.

## Configuration:
Prior to running, update the `config.yaml` file with the path to your kmer file. The path is currently set to the sample kmer txt file in the `sample_data` folder.

## Python Scripts:
- `build_adjacency_list.py`: used to generate the adjacency list from the txt file (path of the txt file inout in the config file)
- `adjacency_to_fastg.py`: used to convert the adjacency list into a FASTG file

## Bash Code:
To run the program via Bash use the following code while in the downloaded project directory:

```bash
snakemake -n -p # dry run 
snakemake --cores 4 --forceall # real run
```

## Results:
Running the code will automatically result in the following files in the `outputs` folder:

- `outputs/adjacency_list.txt`
- `output/adjacency_list.fastg`


## Using Bandage:

Bandage can be downloaded via the `Bandage` folder, containing a zip file for the software for Mac and a sample output de Bruijn graph for reference. Installation can also be done with the following link below:

Bandage Installation: https://rrwick.github.io/Bandage/

Following installation, import the `adjacency_list.fastg` file into Bandage to view your graph.

## Environment
The exact conda environment is also available by accessing the `conda_environment.yml`
Run the following command in your terminal to actiavte/install it:

`conda env create -f conda_environment.yml`






