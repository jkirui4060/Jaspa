"""
Configuration Loader
Reads Jaspa YAML configuration files.
"""

import yaml
from pathlib import Path


class ConfigLoader:

    def __init__(self):

        project_root = Path(__file__).resolve().parents[3]

        config_path = (
            project_root
            / "configs"
            / "providers.yaml"
        )

        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

    def get_primary_reasoning_provider(self):

        return self.config["reasoning"]["primary"]

    def get_provider(self, name):

        return self.config["providers"].get(name)

    def get_all(self):

        return self.config

    def get_routing(self):

        return self.config.get("routing", {})
