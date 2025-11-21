"""Test to reproduce the numpy array patch issue"""
from unittest.mock import patch
import numpy as np

@patch(target='os.path.exists', new=np.array([-5.5, 3.0]))
def test_with_numpy_array_patch(mock_exists):
    """This test should fail during collection with ValueError"""
    pass

if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
