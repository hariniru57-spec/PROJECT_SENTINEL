import os
from adaption import Adaption

api_key = os.getenv("ADAPTION_API_KEY")

if not api_key:
    raise ValueError("ADAPTION_API_KEY is missing")

client = Adaption(api_key=api_key)

file_path = os.path.expanduser(
    "~/Downloads/project_sentinel_server_metrics_1000.csv"
)

result = client.datasets.upload_file(file_path)

print("Upload request submitted successfully!")
print(result)
