from setuptools import find_packages, setup


setup(
    name="album-music-video-generator",
    version="0.1.0",
    description="Render full-album music videos from OrpheusDL downloads.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    python_requires=">=3.9",
    package_dir={"": "src"},
    packages=find_packages("src"),
    entry_points={
        "console_scripts": [
            "album-video=album_music_video_generator.cli:main",
        ],
    },
)
