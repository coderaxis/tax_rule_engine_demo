#!/usr/bin/env python3
"""
Validation Test Script for Tax Rule Evaluation Engine

This script demonstrates all the validation rules built into the system.
"""

import json

import requests


def test_validation_rules():
    """Test all validation rules in the tax rule engine."""
    
    base_url = "http://localhost:8000"
    
    print("🧪 Tax Rule Engine - Validation Tests")
    print("=" * 50)
    
    # Test 1: Age validation - too young
    print("\n1️⃣ Testing Age Validation (Too Young)")
    print("-" * 30)
    test_data = {
        "age": 0,
        "income": 500000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 0,
        "home_loan_interest": 0,
        "nps_contribution": 0
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        print(f"❌ Expected validation error, got status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 2: Age validation - too old
    print("\n2️⃣ Testing Age Validation (Too Old)")
    print("-" * 30)
    test_data = {
        "age": 150,
        "income": 500000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 0,
        "home_loan_interest": 0,
        "nps_contribution": 0
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        print(f"❌ Expected validation error, got status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 3: Senior citizen age validation
    print("\n3️⃣ Testing Senior Citizen Age Validation")
    print("-" * 30)
    test_data = {
        "age": 55,
        "income": 500000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": True,  # Invalid: age < 60
        "medical_expenses": 0,
        "home_loan_interest": 0,
        "nps_contribution": 0
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        print(f"❌ Expected validation error, got status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 4: Negative income validation
    print("\n4️⃣ Testing Negative Income Validation")
    print("-" * 30)
    test_data = {
        "age": 25,
        "income": -1000,  # Invalid: negative income
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 0,
        "home_loan_interest": 0,
        "nps_contribution": 0
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        print(f"❌ Expected validation error, got status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 5: Invalid employment type
    print("\n5️⃣ Testing Invalid Employment Type")
    print("-" * 30)
    test_data = {
        "age": 25,
        "income": 500000,
        "type": "invalid_type",  # Invalid: not in enum
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 0,
        "home_loan_interest": 0,
        "nps_contribution": 0
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        print(f"❌ Expected validation error, got status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 6: Negative medical expenses
    print("\n6️⃣ Testing Negative Medical Expenses")
    print("-" * 30)
    test_data = {
        "age": 25,
        "income": 500000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": -5000,  # Invalid: negative value
        "home_loan_interest": 0,
        "nps_contribution": 0
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        print(f"❌ Expected validation error, got status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 7: Valid data (should pass)
    print("\n7️⃣ Testing Valid Data (Should Pass)")
    print("-" * 30)
    test_data = {
        "age": 25,
        "income": 500000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 25000,
        "home_loan_interest": 100000,
        "nps_contribution": 30000
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Validation passed!")
            print(f"   Total Deduction: ₹{result['total_deduction']:,}")
            print(f"   Net Taxable Income: ₹{result['net_taxable_income']:,}")
            print(f"   Applicable Rules: {len(result['applicable_deductions'])}")
        else:
            print(f"❌ Unexpected error: {response.status_code}")
            print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 8: Valid senior citizen data
    print("\n8️⃣ Testing Valid Senior Citizen Data")
    print("-" * 30)
    test_data = {
        "age": 65,
        "income": 800000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": True,  # Valid: age >= 60
        "medical_expenses": 50000,
        "home_loan_interest": 0,
        "nps_contribution": 50000
    }
    
    try:
        response = requests.post(f"{base_url}/simulate", json=test_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Validation passed!")
            print(f"   Total Deduction: ₹{result['total_deduction']:,}")
            print(f"   Net Taxable Income: ₹{result['net_taxable_income']:,}")
            print(f"   Applicable Rules: {len(result['applicable_deductions'])}")
        else:
            print(f"❌ Unexpected error: {response.status_code}")
            print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Request failed: {e}")

def show_validation_summary():
    """Show summary of validation rules."""
    print("\n📋 Validation Rules Summary")
    print("=" * 50)
    
    rules = [
        ("Age", "Must be between 18 and 120 years"),
        ("Income", "Must be non-negative"),
        ("Employment Type", "Must be one of: salaried, self_employed, business, freelancer"),
        ("Senior Citizen", "Must be 60+ years old if marked as senior citizen"),
        ("Medical Expenses", "Must be non-negative"),
        ("Home Loan Interest", "Must be non-negative"),
        ("NPS Contribution", "Must be non-negative"),
        ("Net Taxable Income", "Cannot exceed gross income")
    ]
    
    for i, (field, rule) in enumerate(rules, 1):
        print(f"{i}. {field}: {rule}")

def main():
    """Main function."""
    print("🚀 Tax Rule Engine - Validation Testing")
    print("=" * 60)
    
    try:
        # Test all validation rules
        test_validation_rules()
        
        # Show validation summary
        show_validation_summary()
        
        print("\n🎉 Validation testing completed!")
        print("\nThe validation system ensures data integrity and prevents")
        print("invalid tax calculations by enforcing business rules.")
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API server. Make sure it's running on localhost:8000")
        print("Run: source venv/bin/activate && uvicorn main:app --reload")
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    main() 