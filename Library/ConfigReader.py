import configparser
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def configRead(section, key):
    config = configparser.ConfigParser()
    config_path = os.path.join(BASE_DIR, "ConfigurationFiles", "config.cfg")
    config.read(config_path)
    return config.get(section, key)

def ElementsRead(section, key):
    config = configparser.ConfigParser()
    elements_path = os.path.join(BASE_DIR, "ConfigurationFiles", "elements.cfg")
    config.read(elements_path)
    return config.get(section, key)



# import configparser

# def configRead(section,key):
#     config=configparser.ConfigParser()
#     config.read('../ConfigurationFiles/Config.cfg')

#     return config.get(section,key)
# #print(configRead('Details','APP_URL'))

# def ElementsRead(section,key):
#     config=configparser.ConfigParser()
#     config.read('../ConfigurationFiles/Elements.cfg')
#     return config.get(section,key)



