import sys
import os
from pathlib import Path


def load_env_config(env_name: str = None):
    """
    Load environment configuration based on the provided environment name.

    Args:
        env_name: Environment name (e.g., 'staging', 'production').
                 If None, uses command-line argument or defaults to 'staging'.

    Returns:
        Dictionary containing the configuration for the specified environment.
    """
    # Get environment name from parameter or command-line args
    if env_name is None:
        if len(sys.argv) > 1:
            env_name = sys.argv[1]
        else:
            env_name = "staging"  # Default environment

    # Construct the config file path
    config_dir = Path(__file__).parent
    config_file = config_dir / f"{env_name}_env.py"

    if not config_file.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_file}")

    # Load the module dynamically
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{env_name}_env", config_file)
    config_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(config_module)

    # Extract all uppercase variables as config
    config = {key: getattr(config_module, key) for key in dir(config_module)
              if key.isupper() and not key.startswith('_')}

    return config
