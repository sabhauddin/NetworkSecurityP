'''
The setup.py is an essential part of packaging and 
distributing Python projects. It is used by setuptools (or 
distutils in older python versions) to define the configutaion
of your project, such as its metadata, dependencies, and more
'''

from setuptools import setup, find_packages
from typing import List

def get_requirements()->List[str]:
    '''This function will return list of requirments'''
    requirment_lst:List[str]=[]
    try :
        with open('requirments.txt','r') as file:
            # Read lines from the file 
            lines=file.readlines()
            #  process each line 
            for line in lines:
                requirment=line.strip()
                # ignore empty lines and -e .
                if requirment and requirment!='-e .':
                     requirment_lst.append(requirment)

    except FileNotFoundError:
        print("requirments.txt file not found")

    return requirment_lst

setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="Mohammad Sabhauddin",
    author_email="sabhauddin000@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)