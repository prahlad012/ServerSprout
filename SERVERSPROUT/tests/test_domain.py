import unittest
from src.models.domain import Domain

class TestDomainModel(unittest.TestCase):

    def test_domain_creation(self):
        domain = Domain(1, "example.com")
        self.assertEqual(domain.name, "example.com")
        self.assertEqual(domain.status, "Inactive")

    def test_activate_deactivate(self):
        domain = Domain(1, "example.com")
        domain.activate()
        self.assertEqual(domain.status, "Active")
        domain.deactivate()
        self.assertEqual(domain.status, "Inactive")

    def test_add_dns_record(self):
        domain = Domain(1, "example.com")
        domain.add_dns_record("A record")
        self.assertIn("A record", domain.dns_records)

if __name__ == "__main__":
    unittest.main()
