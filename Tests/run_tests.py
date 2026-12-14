import unittest

from Tests.tests_domain import TestDomain
from Tests.tests_repository import TestRepository
from Tests.tests_service import TestService
from Tests.tests_validation import TestValidation


def run_tests():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestDomain))
    suite.addTests(loader.loadTestsFromTestCase(TestRepository))
    suite.addTests(loader.loadTestsFromTestCase(TestService))
    suite.addTests(loader.loadTestsFromTestCase(TestValidation))

    result = unittest.TextTestRunner().run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    run_tests()
