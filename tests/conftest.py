"""Shared pytest fixtures for MMC Chart Understanding project."""

import pytest
import tempfile
import shutil
import json
import os
from pathlib import Path


@pytest.fixture
def temp_dir():
    """Create a temporary directory that gets cleaned up after the test."""
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir)


@pytest.fixture
def sample_json_data():
    """Provide sample JSON data for testing."""
    return {
        "test_key": "test_value",
        "nested": {"inner_key": "inner_value"},
        "list_data": [1, 2, 3, 4, 5]
    }


@pytest.fixture
def sample_eval_data():
    """Provide sample evaluation data for testing."""
    return [
        {
            'id': 'test_1',
            'question_type': 'multiple-choice',
            'answer': 'A',
            'all_choices': ['A', 'B', 'C'],
            'index2ans': {'A': 'correct answer', 'B': 'wrong answer', 'C': 'another wrong'},
            'response': 'The answer is A'
        },
        {
            'id': 'test_2', 
            'question_type': 'open',
            'answer': '42',
            'response': 'The result is 42'
        }
    ]


@pytest.fixture
def mock_file_system(temp_dir):
    """Create a mock file system structure for testing."""
    # Create directories
    test_data_dir = os.path.join(temp_dir, 'test_data')
    os.makedirs(test_data_dir, exist_ok=True)
    
    category_dir = os.path.join(test_data_dir, 'Electronics and Electrical Engineering')
    os.makedirs(category_dir, exist_ok=True)
    
    # Create sample output.json
    sample_output = [
        {
            'id': 'validation_Electronics_1',
            'question_type': 'multiple-choice', 
            'answer': 'A',
            'all_choices': ['A', 'B'],
            'index2ans': {'A': 'yes, saturation', 'B': 'no, not in saturation'},
            'response': 'yes, saturation'
        }
    ]
    
    output_file = os.path.join(category_dir, 'output.json')
    with open(output_file, 'w') as f:
        json.dump(sample_output, f)
    
    return {
        'temp_dir': temp_dir,
        'test_data_dir': test_data_dir,
        'category_dir': category_dir,
        'output_file': output_file
    }


@pytest.fixture
def mock_responses():
    """Provide mock response data for testing parsing functions."""
    return {
        'multiple_choice': {
            'with_brackets': 'I think the answer is (A) because...',
            'without_brackets': 'The correct answer is A',
            'with_content': 'The answer is yes, saturation',
            'multiple_candidates': 'Both A and B could be correct, but I choose A',
            'no_clear_answer': 'This is a difficult question without clear indicators'
        },
        'open_response': {
            'simple_number': 'The result is 42',
            'with_explanation': 'After calculating, the final answer is 3.14',
            'scientific_notation': 'The value is 1.5e-6',
            'with_commas': 'The total is 1,234,567',
            'complex_response': 'First we calculate X, then Y. Therefore the result is 25.5'
        }
    }


@pytest.fixture
def mock_config():
    """Provide mock configuration data."""
    return {
        'categories': [
            'Electronics',
            'Physics', 
            'Chemistry',
            'Biology'
        ],
        'test_settings': {
            'timeout': 30,
            'retries': 3,
            'verbose': True
        }
    }


@pytest.fixture(autouse=True)
def reset_random_seed():
    """Reset random seed before each test for reproducibility."""
    import random
    import numpy as np
    
    random.seed(42)
    np.random.seed(42)


@pytest.fixture(scope="session")
def project_root():
    """Get the project root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def captured_output():
    """Capture stdout/stderr for testing print statements."""
    import sys
    from io import StringIO
    
    old_stdout = sys.stdout
    old_stderr = sys.stderr
    
    stdout_capture = StringIO()
    stderr_capture = StringIO()
    
    sys.stdout = stdout_capture
    sys.stderr = stderr_capture
    
    yield {
        'stdout': stdout_capture,
        'stderr': stderr_capture
    }
    
    sys.stdout = old_stdout
    sys.stderr = old_stderr