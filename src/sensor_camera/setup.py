from setuptools import find_packages, setup

package_name = "sensor_camera"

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
            "camera_node = sensor_camera.camera_node:main",
            "camera_viewer = sensor_camera.camera_viewer:main",
            "camera_info = sensor_camera.camera_info:main",
            "ai_detection_node  = sensor_camera.ai_detection_node:main",
        ],
    },
)
