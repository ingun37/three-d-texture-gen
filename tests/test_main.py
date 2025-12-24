import unittest
from unittest.mock import patch
import os
import shutil
from main import create_grayscale_progression

class TestGrayscaleProgression(unittest.TestCase):
    def setUp(self):
        self.test_output_dir = "test_output"
        if os.path.exists(self.test_output_dir):
            shutil.rmtree(self.test_output_dir)

    def tearDown(self):
        if os.path.exists(self.test_output_dir):
            shutil.rmtree(self.test_output_dir)

    @patch('builtins.input')
    def test_create_grayscale_progression_success(self, mock_input):
        # Mocking inputs: image path, number of images (N), output directory
        mock_input.side_effect = [
            "tests/uv_grid_opengl_small.png",
            "3",
            self.test_output_dir
        ]

        # Run the function
        create_grayscale_progression()

        # Check if output directory was created
        self.assertTrue(os.path.exists(self.test_output_dir))

        # Check if N images were created
        for i in range(3):
            self.assertTrue(os.path.exists(os.path.join(self.test_output_dir, f"{i}.png")))

if __name__ == '__main__':
    unittest.main()
