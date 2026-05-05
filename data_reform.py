import csv

# Open the input file and process it
with open('SNPeff_annotation.txt', 'r') as infile, open('SNPeff_filtered1.txt', 'w', newline='') as outfile:
    reader = csv.reader(infile, delimiter='\t')  # Reading as tab-separated values
    writer = csv.writer(outfile, delimiter='\t')  # Writing as tab-separated values

    for row in reader:
        # Split the 4th column by commas (since it contains multiple annotations)
        annotations = row[3].split(',')

        # Initialize a new version of the 4th column
        modified_col4 = []

        # Loop over each annotation in the 4th column
        for annotation in annotations:
            fields = annotation.split('|')  # Split the annotation by '|'
            if len(fields) > 1 and fields[1] in ['HIGH', 'MODERATE']:  # Check if the second field is HIGH or MODERATE
                # Append the modified version (e.g., "HIGH|GENE_NAME")
                modified_col4.append(f'{fields[1]}|{fields[3]}')  # fields[3] contains the gene name

        # If modified_col4 is not empty, this means the row contains "HIGH" or "MODERATE" annotations
        if modified_col4:
            # Replace the 4th column with the filtered annotations
            row[3] = ','.join(modified_col4)
            # Write the row to the output file
            writer.writerow(row)
