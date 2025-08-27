import sys
import os
from dotenv import load_dotenv

# Default environment is "dev"
env = sys.argv[1] if len(sys.argv) > 1 else "dev"
env_file = f".env.{env}"

# Load base .env first
load_dotenv(".env")

# Load the environment-specific file
if os.path.exists(env_file):
    load_dotenv(env_file, override=True)
    print(f"Loaded {env_file}")

else:
    print(f"Warning: {env_file} not found, using base .env only.")

db_url = os.getenv("DB_URL")

