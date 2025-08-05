# Test Suite for Tax Rule Evaluation Engine

This directory contains all test scripts and sample data for the Tax Rule Evaluation Engine.

## 📁 **Test Files**

### **Core Test Scripts**

- `test_demo.py` - Core functionality testing with multiple scenarios
- `validation_test.py` - Comprehensive validation rule testing
- `swagger_examples_test.py` - Swagger documentation examples testing
- `all_endpoints_test.py` - Complete API endpoint testing

### **Sample Data**

- `sample_input.json` - Example request data for testing

## 🚀 **How to Run Tests**

### **Prerequisites**

Make sure the FastAPI server is running:

```bash
# From the project root
source venv/bin/activate
uvicorn main:app --reload
```

### **Running Tests**

#### **1. Core Functionality Test**

```bash
# From the project root
python tests/test_demo.py
```

#### **2. Validation Testing**

```bash
# From the project root
python tests/validation_test.py
```

#### **3. Swagger Examples Test**

```bash
# From the project root
python tests/swagger_examples_test.py
```

#### **4. All Endpoints Test**

```bash
# From the project root
python tests/all_endpoints_test.py
```

### **Running All Tests**

```bash
# From the project root
for test in tests/*.py; do
    if [[ $test != tests/__init__.py && $test != tests/README.md ]]; then
        echo "Running $(basename $test)..."
        python $test
        echo "----------------------------------------"
    fi
done
```

## 🧪 **Test Scenarios**

### **test_demo.py**

- Basic salaried employee scenarios
- Senior citizen tax calculations
- Self-employed professional deductions
- Young freelancer benefits
- Direct rule engine testing
- API endpoint testing

### **validation_test.py**

- Age validation (too young, too old)
- Senior citizen age requirements
- Negative income validation
- Invalid employment types
- Negative financial fields
- Valid data scenarios

### **swagger_examples_test.py**

- All 5 Swagger examples testing
- Interactive documentation verification
- Example data validation
- Swagger UI functionality

### **all_endpoints_test.py**

- Root endpoint testing
- Health check verification
- Examples endpoint testing
- Rules summary testing
- Tax simulation testing
- Raw simulation testing
- Rules reload testing
- PDF generation testing

## 📊 **Expected Results**

All tests should pass with:

- ✅ Successful API responses
- ✅ Proper validation error handling
- ✅ Correct tax calculations
- ✅ Professional error messages
- ✅ Comprehensive coverage

## 🔧 **Troubleshooting**

### **Common Issues**

1. **Server Not Running**

   ```
   ❌ Cannot connect to API server
   ```

   **Solution:** Start the server with `uvicorn main:app --reload`

2. **Import Errors**

   ```
   ModuleNotFoundError: No module named 'requests'
   ```

   **Solution:** Install dependencies with `pip install -r requirements.txt`

3. **Validation Errors**
   ```
   Validation errors in test data
   ```
   **Solution:** Check that test data follows the validation rules

### **Test Data Validation**

All test data in `sample_input.json` and test scripts follows:

- Age: 18-120 years
- Income: Non-negative values
- Employment types: Valid enum values
- Financial fields: Non-negative values
- Business logic: Cross-field validation

## 📈 **Test Coverage**

The test suite covers:

- ✅ All API endpoints
- ✅ All validation rules
- ✅ All tax calculation scenarios
- ✅ Error handling
- ✅ Swagger documentation
- ✅ Response formats
- ✅ Business logic

## 🎯 **Quality Assurance**

These tests ensure:

- **Functionality**: All features work correctly
- **Validation**: Proper error handling
- **Documentation**: Examples are accurate
- **Performance**: API responds quickly
- **Reliability**: Consistent results
- **Professional**: Production-ready quality
