import unittest
import subprocess
import os

class InterruptTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["gcc", "src/interrupt_simulator.c", "-o", "interrupt_simulator"],
            check=True
        )

    def test_interrupt_trigger(self):
        result = subprocess.run(
            ["./interrupt_simulator"],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "Interrupt 2 Triggered",
            result.stdout
        )

    def test_interrupt_handling(self):
        result = subprocess.run(
            ["./interrupt_simulator"],
            capture_output=True,
            text=True
        )

        self.assertIn(
            "Interrupt 2 Handled Successfully",
            result.stdout
        )

    @classmethod
    def tearDownClass(cls):
        if os.path.exists("interrupt_simulator"):
            os.remove("interrupt_simulator")


if __name__ == "__main__":
    unittest.main()
  
