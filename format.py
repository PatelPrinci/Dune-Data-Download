import csv

def format_contracts(csv_file_path, output_file_path):
    with open(csv_file_path, mode='r', encoding='utf-8-sig') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # Skip header

        formatted_entries = []
        for row in reader:
            contract_address = row[0].strip()
            decimal = int(row[1].strip())  # Decimals are in the second column
            symbol = row[2].strip()  # Symbol is in the third column

            formatted_entry = f"(0x{contract_address.lower()}, '{symbol}', {decimal})"
            formatted_entries.append(formatted_entry)
        
        # Join with commas and line breaks for final formatting
        output = ',\n    '.join(formatted_entries)

        # Save to file
        with open(output_file_path, mode='w', encoding='utf-8') as outfile:
            outfile.write(output)
        
        print(f"Formatted output saved to {output_file_path}")

# Example usage:
csv_file = 'corn.csv'
output_file = 'corn_tokens.txt'
format_contracts(csv_file, output_file)
