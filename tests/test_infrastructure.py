"""Test to validate the testing infrastructure setup."""

import pytest
import os
import sys
from pathlib import Path

# Add the Eval directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent.parent / "Eval"))

def test_pytest_is_working():
    """Basic test to ensure pytest is working."""
    assert True


def test_pytest_markers():
    """Test that custom markers are recognized."""
    # This test should run without warnings about unknown markers
    pass


@pytest.mark.unit
def test_unit_marker():
    """Test with unit marker."""
    assert 1 + 1 == 2


@pytest.mark.integration  
def test_integration_marker():
    """Test with integration marker."""
    assert "hello" + " " + "world" == "hello world"


@pytest.mark.slow
def test_slow_marker():
    """Test with slow marker."""
    import time
    time.sleep(0.01)  # Minimal delay to simulate slow test
    assert True


def test_fixtures_are_available(temp_dir, sample_json_data):
    """Test that our custom fixtures work."""
    assert os.path.exists(temp_dir)
    assert isinstance(sample_json_data, dict)
    assert "test_key" in sample_json_data


def test_mock_responses_fixture(mock_responses):
    """Test the mock responses fixture."""
    assert "multiple_choice" in mock_responses
    assert "open_response" in mock_responses
    assert "with_brackets" in mock_responses["multiple_choice"]


def test_sample_eval_data_fixture(sample_eval_data):
    """Test the sample evaluation data fixture."""
    assert len(sample_eval_data) == 2
    assert sample_eval_data[0]["question_type"] == "multiple-choice"
    assert sample_eval_data[1]["question_type"] == "open"


def test_mock_file_system(mock_file_system):
    """Test the mock file system fixture."""
    assert os.path.exists(mock_file_system["temp_dir"])
    assert os.path.exists(mock_file_system["output_file"])
    
    # Verify the output.json contains expected data
    import json
    with open(mock_file_system["output_file"], 'r') as f:
        data = json.load(f)
    assert len(data) == 1
    assert data[0]["id"] == "validation_Electronics_1"


def test_project_structure():
    """Test that the project structure is as expected."""
    project_root = Path(__file__).parent.parent
    
    # Check main directories exist
    assert (project_root / "Eval").exists()
    assert (project_root / "tests").exists()
    assert (project_root / "pyproject.toml").exists()
    
    # Check Eval module files
    assert (project_root / "Eval" / "eval.py").exists()
    assert (project_root / "Eval" / "utils.py").exists()
    
    # Check test structure
    assert (project_root / "tests" / "unit").exists()
    assert (project_root / "tests" / "integration").exists()
    assert (project_root / "tests" / "conftest.py").exists()


def test_imports_work():
    """Test that we can import our modules."""
    try:
        from Eval import utils
        from Eval.utils import save_json, CAT_SHORT2LONG
        assert hasattr(utils, 'parse_multi_choice_response')
        assert hasattr(utils, 'evaluate')
        assert isinstance(CAT_SHORT2LONG, dict)
        assert callable(save_json)
    except ImportError as e:
        pytest.fail(f"Failed to import required modules: {e}")


def test_coverage_will_work():
    """Test that coverage tracking will work by importing our main modules."""
    try:
        # Import modules that should be covered
        from Eval.utils import normalize_str, extract_numbers
        
        # Call a simple function to ensure it's tracked
        result = normalize_str("Test123")
        assert isinstance(result, list)
        
        numbers = extract_numbers("The answer is 42.5")
        assert len(numbers) >= 0
        
    except Exception as e:
        pytest.fail(f"Coverage test failed: {e}")


class TestClassExample:
    """Example test class to verify class-based tests work."""
    
    def test_class_method(self):
        """Test method within a class."""
        assert hasattr(self, '__class__')
    
    def test_another_class_method(self, temp_dir):
        """Test class method with fixture."""
        assert os.path.exists(temp_dir)