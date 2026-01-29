import os
import yaml

class Config:
    """Manage application configuration"""

    DEFAULT_CONFIG = {
        "file_handling": {
            "allowed_extensions": [".txt"],
            "max_file_size": 10485760,  # 10MB
            "default_encoding": "utf-8",
            "fallback_encodings": ["latin-1", "cp1252"]
        },
        "eligibility": {
            "rejected_threshold": 0,
            "not_eligible_max": 2,
            "eligible_min": 3,
            "eligible_max": 6,
            "highly_eligible_min": 7
        },
        "ui": {
            "theme": "soft",
            "allow_multiple_files": False,
            "auto_process": False
        }
    }

    def __init__(self, config_file="config.yaml"):
        self.config = self.load_config(config_file)

    def load_config(self, config_file):
        """Load configuration from file or use defaults"""
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                loaded = yaml.safe_load(f)
                if loaded:
                     # Deep merge
                     # We need to copy default config deeply if we want to preserve it,
                     # but here we just want a starting point.
                     # Since DEFAULT_CONFIG has nested dicts, we should copy it carefully or just rely on recursion.
                     # However, deep_merge modifies the first argument in place in my implementation below.
                     # So we should pass a copy.
                     import copy
                     base = copy.deepcopy(self.DEFAULT_CONFIG)
                     config = self.deep_merge(base, loaded)
                     return config
        return self.DEFAULT_CONFIG

    def deep_merge(self, base, update):
        """Deep merge two dictionaries"""
        for key, value in update.items():
            if isinstance(value, dict) and key in base and isinstance(base[key], dict):
                base[key] = self.deep_merge(base[key], value)
            else:
                base[key] = value
        return base

    def get(self, section, key=None):
        """Get config value safely"""
        if key:
            return self.config.get(section, {}).get(key)
        return self.config.get(section)
