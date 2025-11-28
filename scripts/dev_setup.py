# --------------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for license information.
# --------------------------------------------------------------------------------------------

from __future__ import print_function
import os
import sys

# Add the scripts directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from common import exec_command

print('Running dev setup...')

root_dir = os.path.abspath(os.path.join(os.path.abspath(__file__), '..', '..'))
print('Root directory \'{}\'\n'.format(root_dir))

exec_command('python -m pip install --upgrade pip', cwd=root_dir)
exec_command('python -m pip install --upgrade wheel', cwd=root_dir)

# install general requirements
if os.path.isfile(os.path.join(root_dir, 'requirements.txt')):
    exec_command('pip install -r requirements.txt', cwd=root_dir)

# install dev packages
exec_command('pip install -e azure-devops', cwd=root_dir)

# install packaging requirements
if os.path.isfile(os.path.join(root_dir, 'scripts', 'packaging_requirements.txt')):
    exec_command('pip install -r scripts/packaging_requirements.txt', cwd=root_dir)
