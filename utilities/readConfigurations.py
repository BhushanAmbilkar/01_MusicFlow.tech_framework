
import configparser

config = configparser.RawConfigParser()
config.read("E:\\Intershala\\02_MusicFlow_tech_framework\\configuration\\config.ini")


class ReadConfiguration:
    @staticmethod
    def get_url():
        url = config.get("common info", "Url")
        return url

    @staticmethod
    def get_username():
        username = config.get("common info", "Username")
        return username

    @staticmethod
    def get_password():
        password = config.get("common info", "Password")
        return password
