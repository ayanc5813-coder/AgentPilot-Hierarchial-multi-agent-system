from setuptools import setup, find_packages

# Read requirements
with open("requirements.txt", encoding="utf-8") as f:
    required = f.read().splitlines()

# Read README safely
with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="AgentPilot",
    packages=find_packages(),
    long_description=long_description,
    long_description_content_type="text/markdown",
    include_package_data=True,
    python_requires=">=3.6",
    install_requires=required,
)