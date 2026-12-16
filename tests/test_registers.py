import unittest
import subprocess
import os

class SoCRegisterTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        source = "src/soc_simulator.c"
        output = "soc_simulator"

        subprocess.run(
            ["gcc", source, "-o", output],
            check=True
        )

        cls.output = output

    def test_register_simulation(self):
        result = subprocess.run(
            ["./" + self.output],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("SoC Register Simulation Started", result.stdout)

    def test_register_values(self):
        result = subprocess.run(
            ["./" + self.output],
            capture_output=True,
            text=True
        )

        self.assertIn("Read Register 0: 100", result.stdout)
        self.assertIn("Read Register 1: 200", result.stdout)

    @classmethod
    def tearDownClass(cls):
        if os.path.exists(cls.output):
            os.remove(cls.output)


if __name__ == "__main__":
    unittest.main()
  
