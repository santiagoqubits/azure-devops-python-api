# --------------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for license information.
# --------------------------------------------------------------------------------------------

from __future__ import print_function

import sys
import glob
import os
from subprocess import check_call, CalledProcessError

def exec_command(command, cwd=None, stdout=None):
    """
    Execute a command and exit if it fails.
    """
    try:
        print('Executing: ' + command)
        check_call(command.split(), cwd=cwd, stdout=stdout)
        print()
    except CalledProcessError as err:
        print(err, file=sys.stderr)
        sys.exit(1)

def find_files(pattern):
    """
    Find files that match a pattern.
    """
    root_dir = os.path.abspath(os.path.join(os.path.abspath(__file__), '..', '..'))
    return [file for root, dirs, files in os.walk(root_dir)
            for file in glob.glob(os.path.join(root, pattern))]
