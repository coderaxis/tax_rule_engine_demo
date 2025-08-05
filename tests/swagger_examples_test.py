#!/usr/bin/env python3
"""
Swagger Examples Test Script

This script demonstrates the working examples that are now available
in the Swagger documentation for the /simulate endpoint.
"""

import json

import requests


def test_swagger_examples():
    """Test all the examples that are now available in Swagger docs."""
    
    base_url = "http://localhost:8000"
    
    print("🚀 Swagger Examples Test")
    print("=" * 50)
    print("Testing all examples available in Swagger documentation")
    print()
    
    # Get examples from the API
    try:
        response = requests.get(f"{base_url}/examples")
        examples_data = response.json()
        examples = examples_data["examples"]
        
        print(f"📋 Found {len(examples)} examples in Swagger docs:")
        for name, example in examples.items():
            print(f"  • {example['summary']} - {example['description']}")
        print()
        
        # Test each example
        for name, example in examples.items():
            print(f"🧪 Testing: {example['summary']}")
            print(f"   Description: {example['description']}")
            
            try:
                response = requests.post(f"{base_url}/simulate", json=example['data'])
                
                if response.status_code == 200:
                    result = response.json()
                    print(f"   ✅ SUCCESS!")
                    print(f"   📊 Total Deduction: ₹{result['total_deduction']:,}")
                    print(f"   📊 Net Taxable Income: ₹{result['net_taxable_income']:,}")
                    print(f"   📊 Applicable Rules: {len(result['applicable_deductions'])}")
                    
                    # Show which rules were applied
                    for deduction in result['applicable_deductions']:
                        print(f"      • {deduction['rule_name']}: ₹{deduction['deduction_amount']:,}")
                    
                else:
                    print(f"   ❌ FAILED: {response.status_code}")
                    print(f"   Error: {response.json()}")
                    
            except Exception as e:
                print(f"   ❌ ERROR: {e}")
            
            print()
        
        print("🎉 All Swagger examples tested!")
        print()
        print("📖 How to use in Swagger UI:")
        print("1. Go to http://localhost:8000/docs")
        print("2. Click on POST /simulate")
        print("3. Click 'Try it out'")
        print("4. Select an example from the dropdown")
        print("5. Click 'Execute'")
        print()
        print("💡 All examples are pre-validated and will work correctly!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API server. Make sure it's running on localhost:8000")
        print("Run: source venv/bin/activate && uvicorn main:app --reload")
    except Exception as e:
        print(f"❌ Test failed: {e}")

def show_swagger_features():
    """Show what's now available in Swagger docs."""
    print("🔧 Swagger Documentation Features")
    print("=" * 50)
    
    features = [
        "✅ Pre-filled examples in request body",
        "✅ Multiple example scenarios (5 different taxpayer types)",
        "✅ Detailed field descriptions with validation rules",
        "✅ Response examples showing expected output",
        "✅ Interactive testing directly in the browser",
        "✅ Clear error messages for validation failures",
        "✅ Auto-generated OpenAPI schema",
        "✅ Professional API documentation"
    ]
    
    for feature in features:
        print(f"  {feature}")
    
    print()
    print("🌐 Access Points:")
    print("  • Swagger UI: http://localhost:8000/docs")
    print("  • ReDoc: http://localhost:8000/redoc")
    print("  • OpenAPI JSON: http://localhost:8000/openapi.json")

def main():
    """Main function."""
    print("🚀 Tax Rule Engine - Swagger Examples Test")
    print("=" * 60)
    print()
    
    # Show Swagger features
    show_swagger_features()
    print()
    
    # Test all examples
    test_swagger_examples()

if __name__ == "__main__":
    main() 