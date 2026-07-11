def __init__(self):
    self.api_key = os.getenv("MESH_API_KEY")
    self.base_url = os.getenv("MESH_BASE_URL")

    print("API Key Loaded:", bool(self.api_key))
    print("Base URL:", self.base_url)