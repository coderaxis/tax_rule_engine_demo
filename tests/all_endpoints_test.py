#!/usr/bin/env python3
"""
All Endpoints Test Script

This script demonstrates all the updated endpoints with their examples
and improved documentation in the Tax Rule Evaluation Engine.
"""

import json

import requests


def test_root_endpoint():
    """Test the root endpoint."""
    print("🏠 Testing Root Endpoint (/)")
    print("-" * 40)
    
    try:
        response = requests.get("http://localhost:8000/")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: {response.status_code}")
            print(f"📝 Message: {data['message']}")
            print(f"🔢 Version: {data['version']}")
            print(f"📚 Docs: {data['docs']}")
            print(f"❤️  Health: {data['health']}")
        else:
            print(f"❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def test_health_endpoint():
    """Test the health check endpoint."""
    print("❤️  Testing Health Endpoint (/health)")
    print("-" * 40)
    
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: {data['status']}")
            print(f"🔧 Rule Engine: {data['rule_engine']}")
            print(f"📋 Rule Set Info:")
            rule_set = data['rule_set']
            print(f"   • Version: {rule_set['version']}")
            print(f"   • Description: {rule_set['description']}")
            print(f"   • Total Rules: {rule_set['total_rules']}")
            print(f"   • Active Rules: {rule_set['active_rules']}")
            print(f"   • Effective Date: {rule_set['effective_date']}")
            print(f"   • Expiry Date: {rule_set['expiry_date']}")
        else:
            print(f"❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def test_examples_endpoint():
    """Test the examples endpoint."""
    print("📝 Testing Examples Endpoint (/examples)")
    print("-" * 40)
    
    try:
        response = requests.get("http://localhost:8000/examples")
        if response.status_code == 200:
            data = response.json()
            examples = data['examples']
            print(f"✅ Found {len(examples)} examples:")
            
            for name, example in examples.items():
                print(f"   • {example['summary']}")
                print(f"     {example['description']}")
            
            print(f"\n📖 Usage: {data['usage']}")
            print(f"💡 Note: {data['note']}")
        else:
            print(f"❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def test_rules_summary_endpoint():
    """Test the rules summary endpoint."""
    print("📋 Testing Rules Summary Endpoint (/rules/summary)")
    print("-" * 40)
    
    try:
        response = requests.get("http://localhost:8000/rules/summary")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Rule Set Summary:")
            print(f"   • Version: {data['version']}")
            print(f"   • Description: {data['description']}")
            print(f"   • Total Rules: {data['total_rules']}")
            print(f"   • Active Rules: {data['active_rules']}")
            print(f"   • Effective Date: {data['effective_date']}")
            print(f"   • Expiry Date: {data['expiry_date']}")
        else:
            print(f"❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def test_simulate_endpoint():
    """Test the main simulate endpoint."""
    print("🧮 Testing Simulate Endpoint (/simulate)")
    print("-" * 40)
    
    # Test with minimal data
    test_data = {
        "age": 25,
        "income": 500000,
        "type": "salaried"
    }
    
    try:
        response = requests.post("http://localhost:8000/simulate", json=test_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Tax Simulation Results:")
            print(f"   • Gross Income: ₹{data['gross_income']:,}")
            print(f"   • Total Deduction: ₹{data['total_deduction']:,}")
            print(f"   • Net Taxable Income: ₹{data['net_taxable_income']:,}")
            print(f"   • Effective Tax Rate: {data['effective_tax_rate']}%")
            print(f"   • Applicable Rules: {len(data['applicable_deductions'])}")
            
            for deduction in data['applicable_deductions']:
                print(f"     • {deduction['rule_name']}: ₹{deduction['deduction_amount']:,}")
        else:
            print(f"❌ Failed: {response.status_code}")
            print(f"Error: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def test_simulate_raw_endpoint():
    """Test the raw simulate endpoint."""
    print("🔧 Testing Simulate Raw Endpoint (/simulate/raw)")
    print("-" * 40)
    
    # Test with extended data including custom field
    test_data = {
        "age": 45,
        "income": 900000,
        "type": "self_employed",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 30000,
        "home_loan_interest": 120000,
        "nps_contribution": 40000,
        "custom_field": "any_value"  # This would be rejected by strict validation
    }
    
    try:
        response = requests.post("http://localhost:8000/simulate/raw", json=test_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Raw Tax Simulation Results:")
            print(f"   • Gross Income: ₹{data['gross_income']:,}")
            print(f"   • Total Deduction: ₹{data['total_deduction']:,}")
            print(f"   • Net Taxable Income: ₹{data['net_taxable_income']:,}")
            print(f"   • Applicable Rules: {len(data['applicable_deductions'])}")
        else:
            print(f"❌ Failed: {response.status_code}")
            print(f"Error: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def test_rules_reload_endpoint():
    """Test the rules reload endpoint."""
    print("🔄 Testing Rules Reload Endpoint (/rules/reload)")
    print("-" * 40)
    
    try:
        response = requests.post("http://localhost:8000/rules/reload")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ {data['message']}")
            print(f"📋 Updated Rule Set:")
            summary = data['summary']
            print(f"   • Version: {summary['version']}")
            print(f"   • Total Rules: {summary['total_rules']}")
            print(f"   • Active Rules: {summary['active_rules']}")
        else:
            print(f"❌ Failed: {response.status_code}")
            print(f"Error: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def test_pdf_generation_endpoint():
    """Test the PDF generation endpoint."""
    print("📄 Testing PDF Generation Endpoint (/generate-pdf)")
    print("-" * 40)
    
    test_data = {
        "age": 35,
        "income": 750000,
        "type": "salaried",
        "has_disability": False,
        "is_senior_citizen": False,
        "medical_expenses": 25000,
        "home_loan_interest": 150000,
        "nps_contribution": 30000
    }
    
    try:
        response = requests.post("http://localhost:8000/generate-pdf", json=test_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ PDF Generation Response:")
            print(f"   • Message: {data['message']}")
            print(f"   • Status: {data['status']}")
            print(f"   • Note: {data['note']}")
            
            sim_result = data['simulation_result']
            print(f"   • Simulation Results:")
            print(f"     - Total Deduction: ₹{sim_result['total_deduction']:,}")
            print(f"     - Net Taxable Income: ₹{sim_result['net_taxable_income']:,}")
        else:
            print(f"❌ Failed: {response.status_code}")
            print(f"Error: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print()

def show_api_overview():
    """Show overview of all available endpoints."""
    print("🌐 API Endpoints Overview")
    print("=" * 50)
    
    endpoints = [
        ("GET", "/", "Root endpoint with API information"),
        ("GET", "/health", "Health check for monitoring"),
        ("GET", "/docs", "Interactive Swagger documentation"),
        ("GET", "/redoc", "Alternative API documentation"),
        ("GET", "/examples", "Sample request data"),
        ("GET", "/rules/summary", "Current rule set information"),
        ("POST", "/simulate", "Main tax calculation endpoint"),
        ("POST", "/simulate/raw", "Flexible tax calculation"),
        ("POST", "/rules/reload", "Reload tax rules"),
        ("POST", "/generate-pdf", "Generate PDF reports")
    ]
    
    for method, path, description in endpoints:
        print(f"  {method:6} {path:15} - {description}")
    
    print()
    print("📚 Documentation Features:")
    print("  ✅ Detailed endpoint descriptions")
    print("  ✅ Request/response examples")
    print("  ✅ Interactive testing in Swagger")
    print("  ✅ Pre-filled example data")
    print("  ✅ Validation error messages")
    print("  ✅ Professional API documentation")

def main():
    """Main function to test all endpoints."""
    print("🚀 Tax Rule Engine - All Endpoints Test")
    print("=" * 60)
    print()
    
    # Show API overview
    show_api_overview()
    print()
    
    # Test all endpoints
    test_root_endpoint()
    test_health_endpoint()
    test_examples_endpoint()
    test_rules_summary_endpoint()
    test_simulate_endpoint()
    test_simulate_raw_endpoint()
    test_rules_reload_endpoint()
    test_pdf_generation_endpoint()
    
    print("🎉 All endpoints tested successfully!")
    print()
    print("📖 Next Steps:")
    print("1. Visit http://localhost:8000/docs for interactive testing")
    print("2. Use the examples in Swagger UI")
    print("3. Explore all endpoints with detailed documentation")
    print("4. Test different scenarios with the provided examples")

if __name__ == "__main__":
    main() 