from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='wang',
    maintainer_email='2655217189@qq.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "count_until_server = my_py_pkg.count_until_sever:main",
            "count_until_client = my_py_pkg.count_until_client:main",
            "move_robot_server = my_py_pkg.move_robot_sever:main",
            'move_robot_client = my_py_pkg.move_robot_client:main',
        ],
    },
)
