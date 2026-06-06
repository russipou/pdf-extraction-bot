from setuptools import setup, find_packages

setup(
    name="pdf-extraction-bot",
    version="0.1.0",
    description="A Python bot that extracts structured data from PDFs using LLMs",
    author="Your Name",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "pypdf>=4.0.0",
        "pdfplumber>=0.10.0",
        "python-dotenv>=1.0.0",
        "openai>=1.0.0",
        "requests>=2.31.0",
    ],
)
