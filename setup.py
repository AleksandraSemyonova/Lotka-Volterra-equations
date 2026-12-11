from setuptools import setup, find_packages

setup(
    name='lve',
    version='0.0.1',
    packages=find_packages("."),
    entry_points={
        'console_scripts': [
            'lve=lve.__main__:main',
        ],
    },
    url='https://github.com/AleksandraSemyonova/lve',
    license='Apache-2.0',
    author='Semenova Aleksandra',
    author_email='AlexSergeevna1214@yandex.ru',
    description='Курсовая работа: Визуализация модели Лотки-Вольтерра',
    include_package_data=False,
    package_data={},
    install_requires=['matplotlib'],
)

