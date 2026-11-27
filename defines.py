"""
Definitions for Fina package.
"""
import pathlib
#Versioning
FINA_VERSION_NUMBER = 0.5
FINA_VERSION_NAME = "Wular"

# System Paths
SYSTEM_CONFIG_PATH = "{}/.config/fina".format(pathlib.Path.home())
API_CONFIG_PATH = f"{SYSTEM_CONFIG_PATH}/api_config.json"
