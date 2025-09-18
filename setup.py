from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name='MLOPS-PROJECT-3',
    version='0.1',
    author='Alex-Geraldo',
    packages=find_packages(), # Encontra os packages em src, utils e config
    install_requires=requirements
)
