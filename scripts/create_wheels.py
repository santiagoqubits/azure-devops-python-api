# --------------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for license information.
# --------------------------------------------------------------------------------------------

from __future__ import print_function
import os
import sys

# Add the scripts directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from common import exec_command, find_files

# Find all setup.py files
setup_files = find_files('setup.py')

# sdist packages
for setup_file in setup_files:
    exec_command('python setup.py bdist_wheel --universal', os.path.dirname(setup_file))
