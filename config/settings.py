import os
import yaml

from dotenv import load_dotenv

load_dotenv("config/.env")

with open("config/config.yaml", "r") as file:
    yaml_config = yaml.safe_load(file)

CONFIG = {
    "postgres": {
        "host": os.getenv("POSTGRES_HOST"),
        "port": os.getenv("POSTGRES_PORT"),
        "database": os.getenv("POSTGRES_DB"),
        "user": os.getenv("POSTGRES_USER"),
        "password": os.getenv("POSTGRES_PASSWORD"),
    },
    "logging": {
        "level": os.getenv("LOG_LEVEL"),
        "file": yaml_config["logging"]["file"],
    },
    "model": {
        "name": os.getenv("MODEL_NAME"),
        "version": os.getenv("MODEL_VERSION"),
        "save_path": yaml_config["model"]["save_path"],
    },
    "monitoring": yaml_config["monitoring"],
    "drift": yaml_config["drift"],
}