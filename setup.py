# -*- coding: utf-8 -*-
from setuptools import setup, find_packages

with open('requirements.txt') as f:
	install_requires = f.read().strip().split('\n')

# get version from __version__ variable in copy_child/__init__.py
from copy_child import __version__ as version

setup(
	name='copy_child',
	version=version,
	description='Created a duplicate entry in child table',
	author='Firsterp',
	author_email='support@firsterp.in',
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
