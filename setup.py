from setuptools import setup, find_packages

setup(
    name="socratic-tutor",
    version="1.0.0",
    description="AI-Powered Socratic Dialogue Tutor for Critical Thinking",
    author="Socratic Tutor Team",
    packages=find_packages(),
    install_requires=[
        "fastapi==0.104.1",
        "uvicorn==0.24.0",
        "openai==1.3.7",
        "pydantic==2.5.0",
        "python-multipart==0.0.6",
        "jinja2==3.1.2",
        "python-dotenv==1.0.0",
        "spacy==3.7.2",
        "nltk==3.8.1",
        "textstat==0.7.3",
        "networkx==3.2.1",
        "matplotlib==3.8.2",
        "seaborn==0.13.0",
        "pandas==2.1.4",
        "numpy==1.25.2",
        "scikit-learn==1.3.2",
    ],
    python_requires=">=3.8",
)