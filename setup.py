from setuptools import setup, find_packages

setup(
    name="photo-organizer",
    version="1.0.0",
    description="Organize photos by capture date",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "python-dateutil>=2.8.2",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.7.0",
            "flake8>=6.1.0",
        ],
        "exif": [
            "Pillow>=10.0.0",
            "piexif>=1.1.3",
        ],
    },
    entry_points={
        "console_scripts": [
            "photo-organizer=app.main:main",
        ],
    },
)