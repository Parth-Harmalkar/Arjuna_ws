from setuptools import find_packages, setup

package_name = "sensor_imu"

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
    maintainer_email="parthharmalkar738@gmail.com",
    description="TODO: Package description",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "imu_reader = sensor_imu.imu_reader:main",
            "imu_data_info = sensor_imu.imu_data_info:main",
            "rotation_tracker = sensor_imu.rotation_tracker:main",
            "imu_health = sensor_imu.imu_health:main",
        ],
    },
)
