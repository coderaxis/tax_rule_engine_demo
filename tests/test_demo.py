#!/usr/bin/env python3
"""
Test script to demonstrate the Tax Rule Evaluation Engine functionality.
"""

import json
import os
import sys

import requests

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rules_engine import get_rule_engine


def test_rule_engine_directly():
    """Test the rule engine directly without HTTP."""
    print("🧪 Testing Rule Engine Directly")
    print("=" * 50)
    
    engine = get_rule_engine()
    
    # Test case 1: Basic salaried employee
    test_data_1 = {
        "age": 35,
        "income": 750000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 25000,
        "home_loan_interest": 150000,
        "nps_contribution": 30000
    }
    
    result_1 = engine.simulate_tax(test_data_1)
    print(f"📊 Test Case 1 - Salaried Employee (₹{test_data_1['income']:,}):")
    print(f"   Total Deduction: ₹{result_1.total_deduction:,}")
    print(f"   Net Taxable Income: ₹{result_1.net_taxable_income:,}")
    print(f"   Applicable Rules: {len(result_1.applicable_deductions)}")
    print()
    
    # Test case 2: Senior citizen
    test_data_2 = {
        "age": 65,
        "income": 800000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": True,
        "medical_expenses": 50000,
        "home_loan_interest": 0,
        "nps_contribution": 50000
    }
    
    result_2 = engine.simulate_tax(test_data_2)
    print(f"📊 Test Case 2 - Senior Citizen (₹{test_data_2['income']:,}):")
    print(f"   Total Deduction: ₹{result_2.total_deduction:,}")
    print(f"   Net Taxable Income: ₹{result_2.net_taxable_income:,}")
    print(f"   Applicable Rules: {len(result_2.applicable_deductions)}")
    print()
    
    # Test case 3: Self-employed
    test_data_3 = {
        "age": 42,
        "income": 1200000,
        "type": "self_employed",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 35000,
        "home_loan_interest": 200000,
        "nps_contribution": 50000
    }
    
    result_3 = engine.simulate_tax(test_data_3)
    print(f"📊 Test Case 3 - Self-Employed (₹{test_data_3['income']:,}):")
    print(f"   Total Deduction: ₹{result_3.total_deduction:,}")
    print(f"   Net Taxable Income: ₹{result_3.net_taxable_income:,}")
    print(f"   Applicable Rules: {len(result_3.applicable_deductions)}")
    print()

def test_api_endpoints():
    """Test the FastAPI endpoints."""
    print("🌐 Testing API Endpoints")
    print("=" * 50)
    
    base_url = "http://localhost:8000"
    
    try:
        # Test health endpoint
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
        else:
            print("❌ Health check failed")
        
        # Test examples endpoint
        response = requests.get(f"{base_url}/examples")
        if response.status_code == 200:
            examples = response.json()
            print(f"✅ Examples endpoint working - {len(examples['examples'])} examples available")
        else:
            print("❌ Examples endpoint failed")
        
        # Test simulation endpoint
        test_data = {
            "age": 25,
            "income": 450000,
            "type": "freelancer",
            "has_disability": False,
            "is_senior_citizen": False,
            "medical_expenses": 15000,
            "home_loan_interest": 0,
            "nps_contribution": 20000
        }
        
        response = requests.post(f"{base_url}/simulate", json=test_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Simulation endpoint working")
            print(f"   Young Freelancer (₹{test_data['income']:,}):")
            print(f"   Total Deduction: ₹{result['total_deduction']:,}")
            print(f"   Net Taxable Income: ₹{result['net_taxable_income']:,}")
        else:
            print("❌ Simulation endpoint failed")
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API server. Make sure it's running on localhost:8000")
    except Exception as e:
        print(f"❌ API test failed: {e}")

def show_rule_summary():
    """Show summary of loaded rules."""
    print("📋 Rule Engine Summary")
    print("=" * 50)
    
    engine = get_rule_engine()
    summary = engine.get_rule_summary()
    
    print(f"Version: {summary['version']}")
    print(f"Description: {summary['description']}")
    print(f"Total Rules: {summary['total_rules']}")
    print(f"Active Rules: {summary['active_rules']}")
    print(f"Effective Date: {summary['effective_date']}")
    print(f"Expiry Date: {summary['expiry_date']}")
    print()

def main():
    """Main test function."""
    print("🚀 Tax Rule Evaluation Engine - Demo")
    print("=" * 60)
    print()
    
    # Show rule summary
    show_rule_summary()
    
    # Test rule engine directly
    test_rule_engine_directly()
    
    # Test API endpoints
    test_api_endpoints()
    
    print("🎉 Demo completed!")
    print("\nTo start the API server, run:")
    print("  source venv/bin/activate && uvicorn main:app --reload")
    print("\nThen visit:")
    print("  - API Documentation: http://localhost:8000/docs")
    print("  - Health Check: http://localhost:8000/health")
    print("  - Examples: http://localhost:8000/examples")

if __name__ == "__main__":
    main() 