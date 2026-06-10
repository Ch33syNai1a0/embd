from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="embd",
    version="0.1.0",
    author="Ch33syNai1a0",
    author_email="1521084050@qq.com",
    description="Local semantic search engine powered by embeddings",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Ch33syNai1a0/embd",
    packages=find_packages(),
    install_requires=[],
    entry_points={"console_scripts": ["embd=embd.cli:main"]},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
)
