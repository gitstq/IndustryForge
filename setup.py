"""IndustryForge - 轻量级跨行业AI解决方案模板引擎"""
import os
from setuptools import setup, find_packages

here = os.path.abspath(os.path.dirname(__file__))

setup(
    name="industryforge",
    version="1.0.0",
    description="Lightweight cross-industry AI solution template engine",
    long_description=open(os.path.join(here, "README.md"), encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="IndustryForge Team",
    license="MIT",
    python_requires=">=3.8",
    packages=find_packages(),
    zip_safe=False,
    entry_points={
        "console_scripts": [
            "industryforge=industryforge.cli:main",
            "iforge=industryforge.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Code Generators",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)
