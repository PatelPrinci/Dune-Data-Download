from dune_client.types import QueryParameter
from dune_client.client import DuneClient
import pandas as pd

# Initialize Dune client with your API key
dune = DuneClient("5Ax8y1ahhe51qZWU5Joz8f6c2dhXagJ9")

# Replace with your query id
query_id = 5296135

# Fetch the most recent query results using the query id
result = dune.get_latest_result(query_id)
df = pd.DataFrame(result.result.rows)

df.columns = ['contract_address', 'token0_address', 'token1_address']

# Export the DataFrame to CSV
csv_file = 'saru.csv'
df.to_csv(csv_file, index=False)

print(f"Query results have been saved to {csv_file}")