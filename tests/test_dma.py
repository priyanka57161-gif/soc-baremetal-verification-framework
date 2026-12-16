import unittest
import subprocess
import os

class DMATests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["gcc", "src/dma_simulator.c", "-o", "dma_simulator"],
            check=True
        )

    def test_dma_transfer(self):
        result = subprocess.run(
            ["./dma_simulator"],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "DMA Transfer Completed Successfully",
            result.stdout
        )

    def test_dma_data_values(self):
        result = subprocess.run(
            ["./dma_simulator"],
            capture_output=True,
            text=True
        )

        self.assertIn("Destination[0] = 10", result.stdout)
        self.assertIn("Destination[9] = 100", result.stdout)

    @classmethod
    def tearDownClass(cls):
        if os.path.exists("dma_simulator"):
            os.remove("dma_simulator")


if __name__ == "__main__":
    unittest.main()
  
