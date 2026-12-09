"""
Unit tests for Travel Concierge Agent
"""

import pytest
from utils import (
    validate_input,
    validate_destination,
    validate_interests,
    validate_days,
    validate_all_inputs,
    check_api_key
)


class TestInputValidation:
    """Test input validation functions"""
    
    def test_validate_input_empty(self):
        """Test that empty input returns False"""
        assert validate_input("") == False
    
    def test_validate_input_whitespace(self):
        """Test that whitespace-only input returns False"""
        assert validate_input("   ") == False
    
    def test_validate_input_valid(self):
        """Test that valid input returns True"""
        assert validate_input("Tokyo") == True
    
    def test_validate_input_with_numbers(self):
        """Test input with numbers"""
        assert validate_input("Paris 2024") == True
    
    def test_validate_destination_valid(self):
        """Test valid destination"""
        is_valid, msg = validate_destination("Paris")
        assert is_valid == True
    
    def test_validate_destination_empty(self):
        """Test empty destination"""
        is_valid, msg = validate_destination("")
        assert is_valid == False
    
    def test_validate_destination_too_short(self):
        """Test destination that's too short"""
        is_valid, msg = validate_destination("P")
        assert is_valid == False
    
    def test_validate_destination_too_long(self):
        """Test destination that's too long"""
        is_valid, msg = validate_destination("A" * 101)
        assert is_valid == False
    
    def test_validate_days_valid(self):
        """Test valid number of days"""
        is_valid, days = validate_days(5)
        assert is_valid == True
    
    def test_validate_days_minimum(self):
        """Test minimum days"""
        is_valid, days = validate_days(1)
        assert is_valid == True
    
    def test_validate_days_maximum(self):
        """Test maximum days"""
        is_valid, days = validate_days(365)
        assert is_valid == True
    
    def test_validate_days_zero(self):
        """Test zero days"""
        is_valid, days = validate_days(0)
        assert is_valid == False
    
    def test_validate_days_too_many(self):
        """Test days exceeding maximum"""
        is_valid, days = validate_days(366)
        assert is_valid == False
    
    def test_validate_interests_valid(self):
        """Test valid interests"""
        is_valid, msg = validate_interests(["Adventure", "Food"])
        assert is_valid == True
    
    def test_validate_interests_empty(self):
        """Test empty interests"""
        is_valid, msg = validate_interests([])
        assert is_valid == False
    
    def test_validate_interests_too_many(self):
        """Test too many interests"""
        is_valid, msg = validate_interests([f"Interest{i}" for i in range(11)])
        assert is_valid == False


class TestAllInputsValidation:
    """Test combined input validation"""
    
    def test_validate_all_inputs_valid(self):
        """Test all inputs valid"""
        is_valid, msg = validate_all_inputs(
            "Tokyo",
            5,
            "Medium",
            ["Adventure", "Food"]
        )
        assert is_valid == True
    
    def test_validate_all_inputs_invalid_destination(self):
        """Test invalid destination"""
        is_valid, msg = validate_all_inputs(
            "",
            5,
            "Medium",
            ["Adventure"]
        )
        assert is_valid == False
    
    def test_validate_all_inputs_invalid_days(self):
        """Test invalid days"""
        is_valid, msg = validate_all_inputs(
            "Tokyo",
            0,
            "Medium",
            ["Adventure"]
        )
        assert is_valid == False
    
    def test_validate_all_inputs_invalid_interests(self):
        """Test invalid interests"""
        is_valid, msg = validate_all_inputs(
            "Tokyo",
            5,
            "Medium",
            []
        )
        assert is_valid == False
    
    def test_validate_all_inputs_invalid_budget(self):
        """Test invalid budget"""
        is_valid, msg = validate_all_inputs(
            "Tokyo",
            5,
            "InvalidBudget",
            ["Adventure"]
        )
        assert is_valid == False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
