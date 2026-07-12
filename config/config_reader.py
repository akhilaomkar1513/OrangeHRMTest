from configparser import ConfigParser
import os

config = ConfigParser()

config_path = os.path.join(
    os.path.dirname(__file__),
    "config.ini"
)

config.read(config_path)


class ConfigReader:

    @staticmethod
    def get(key):
        return config.get("DEFAULT", key)