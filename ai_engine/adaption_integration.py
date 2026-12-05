import os
from adaption import Adaption

def connect_adaption():
    if not os.getenv("ADAPTION_API_KEY"):
        raise ValueError("API key missing")

    client = Adaption()
    status = client.datasets.get_status(
        "246e3105-a2c1-470b-9c2c-e4ce207b7fc8"
    )

    print("Adaption API connected!")
    print("Dataset status:", status)

if __name__ == "__main__":
    connect_adaption()