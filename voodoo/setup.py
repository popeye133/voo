from setuptools import setup, find_packages

setup(
    name="popeye_voodoo",
    version="1.0.0",
    description="A simple calculator with voodoo magic ✨",
    author="Popeye Voodoo",
    author_email="popeye@voodoo.com",
    packages=find_packages(),
    install_requires=[
        'discord.py>=2.3.0',
        'requests>=2.31.0',
        'pyautogui>=0.9.54',
        'psutil>=5.9.0',
        'opencv-python>=4.8.0',
        'numpy>=1.24.0'
    ],
    entry_points={
        "console_scripts": [
            "popeye-voodoo=popeye_voodoo.__main__:main"
        ]
    },
    python_requires=">=3.8",
)