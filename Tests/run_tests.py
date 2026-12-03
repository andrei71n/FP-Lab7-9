from Tests.tests_domain import run_domain_tests
from Tests.tests_repository import run_repository_tests
from Tests.tests_service import run_service_tests
from Tests.tests_validation import run_validation_tests

def run_tests():
    run_service_tests()
    run_validation_tests()
    run_repository_tests()
    run_domain_tests()