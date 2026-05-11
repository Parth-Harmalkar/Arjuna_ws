from setuptools import find_packages, setup

package_name = "sensor_lidar"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="pixel",
    maintainer_email="pixel@todo.todo",
    description="TODO: Package description",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "scan_reader = sensor_lidar.scan_reader:main",
            "scan_info = sensor_lidar.scan_info:main",
            "nearest_obstacle = sensor_lidar.nearest_obstacle:main",
            "sector_viewer = sensor_lidar.sector_viewer:main",
            "lidar_health = sensor_lidar.lidar_health:main",
        ],
    },
)
