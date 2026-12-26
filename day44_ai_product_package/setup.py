from setuptools import find_packages, setup

setup(
    name="ai-suite-product",
    version="1.0.0",
    packages=find_packages(),
    description="Packaged AI & ML Product Suite (Day 44)",
    install_requires=["numpy>=1.26.0", "scikit-learn>=1.5.0", "joblib>=1.4.0"],
    entry_points={"console_scripts": ["ai-suite-demo=ai_suite.cli:main"]},
)
