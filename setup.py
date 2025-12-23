"""
Setup configuration for Crisp Nation Restaurant Management System
"""
from setuptools import setup, find_packages

setup(
    name="crispy-nation",
    version="1.0.0",
    packages=find_packages(),
    include_package_data=True,
    python_requires=">=3.9",
    install_requires=[
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0",
        "pydantic>=2.0.0",
        "pydantic-settings>=2.0.0",
        "pandas>=2.0.0",
        "openpyxl>=3.1.0",
        "python-multipart>=0.0.6",
        "sqlalchemy>=2.0.0",
        "alembic>=1.12.0",
        "requests>=2.31.0",
        "jinja2>=3.1.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "flake8>=7.2.0",
            "mypy>=1.5.0",
            "isort>=5.12.0",
        ],
    },
)
