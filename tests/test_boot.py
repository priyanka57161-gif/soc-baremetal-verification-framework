import unittest
import subprocess
import os

class BootSequenceTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["gcc", "src/boot_simulator.c", "-o", "boot_simulator"],
            check=True
        )

    def test_boot_sequence(self):
        result = subprocess.run(
            ["./boot_simulator"],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)

        self.assertIn(
            "SoC Boot Sequence Started",
            result.stdout
        )

        self.assertIn(
            "SoC Boot Sequence Completed Successfully",
            result.stdout
        )

    def test_boot_components(self):
        result = subprocess.run(
            ["./boot_simulator"],
            capture_output=True,
            text=True
        )

        expected_messages = [
            "CPU Initialization Completed",
            "Memory Initialization Completed",
            "Peripheral Initialization Completed",
            "Firmware Loaded Successfully"
        ]

        for message in expected_messages:
            self.assertIn(message, result.stdout)

    @classmethod
    def tearDownClass(cls):
        if os.path.exists("boot_simulator"):
            os.remove("boot_simulator")


if __name__ == "__main__":
    unittest.main()
  
