import yaml
import os
import re
from pathlib import Path


class Config:
    def __init__(self, config_file=None):
        if config_file is None:
            config_file = Path(__file__).parent / 'config.yaml'
        with open(config_file, 'r') as f:
            self._config = yaml.safe_load(f)
        self._expand_env_vars()

    def _expand_env_vars(self):
        """Recursively expand environment variables in config values"""
        def expand_value(value):
            if isinstance(value, str):
                # Replace ${VAR} with environment variable
                return re.sub(r'\$\{([^}]+)\}', lambda m: os.getenv(m.group(1), ''), value)
            elif isinstance(value, dict):
                return {k: expand_value(v) for k, v in value.items()}
            elif isinstance(value, list):
                return [expand_value(item) for item in value]
            return value

        self._config = expand_value(self._config)

    @property
    def environments(self):
        return self._config.get('environments', {})

    @property
    def users(self):
        return self._config.get('users', {})

    @property
    def test_data(self):
        return self._config.get('test_data', {})

    def get_environment(self, env_name):
        return self.environments.get(env_name, {})

    def get_user(self, user_name):
        return self.users.get(user_name, {})

    def get_test_data(self, data_name):
        return self.test_data.get(data_name, {})

    def get_current_environment(self):
        # Get from environment variable, default to 'dev'
        return os.getenv('TEST_ENV', 'dev')

    def get_current_config(self):
        env = self.get_current_environment()
        return self.get_environment(env)


# Global config instance
config = Config()