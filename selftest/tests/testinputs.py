"""Fixture for the self-test of the directory and pip-install inputs.

The name keeps plain pytest discovery at the repository root from picking it up.
"""
import unittest

import six


class Inputs(unittest.TestCase):
    def test_dependency_was_installed(self):
        self.assertTrue(six.PY3)
