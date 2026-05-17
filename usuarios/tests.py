from django.test import TestCase

# Create your tests here.
class DummyTest(TestCase):
    def test_basic_addition(self):
        """A simple test to ensure the CI pipeline runs successfully."""
        self.assertEqual(1 + 1, 2)
