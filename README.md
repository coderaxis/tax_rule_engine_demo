# Tax Rule Evaluation Engine

A FastAPI-based demonstration of a dynamic tax rule evaluation engine that processes user tax data and applies configurable deduction rules.

## 🎯 Features

- **Dynamic Rule Evaluation**: JSON-based rule definitions with support for complex conditional logic
- **Flexible Conditions**: Support for `and`, `or`, `eq`, `lt`, `gt`, `gte`, `lte` operators
- **Nested Logic**: Handle complex nested conditions for sophisticated tax scenarios
- **Input Validation**: Pydantic models ensure data integrity
- **Version Control**: Rule versioning for tracking changes
- **PDF Generation Ready**: Placeholder for ReportLab integration

## 🏗️ Architecture

- **FastAPI**: Modern, fast web framework for building APIs
- **Pydantic**: Data validation and settings management
- **JSON Rules**: Self-contained rule definitions
- **Modular Design**: Clean separation of concerns

## 🚀 Quick Start

1. **Install Dependencies**:

   ```bash
   pip install fastapi uvicorn pydantic
   ```

2. **Run the Application**:

   ```bash
   uvicorn main:app --reload
   ```

3. **Access the API Documentation**:

   - **Swagger UI**: http://localhost:8000/docs
   - **ReDoc**: http://localhost:8000/redoc
   - **Health Check**: http://localhost:8000/health

4. **Test the API**:
   ```bash
   curl -X POST "http://localhost:8000/simulate" \
        -H "Content-Type: application/json" \
        -d @tests/sample_input.json
   ```

## 📁 Project Structure

```
├── main.py              # FastAPI application entry point
├── models.py            # Pydantic data models
├── rules_engine.py      # Rule evaluation logic
├── rules.json           # Tax rule definitions
├── requirements.txt     # Python dependencies
├── start.sh            # Quick start script
├── README.md           # This file
├── tests/              # Test suite and sample data
│   ├── __init__.py
│   ├── README.md
│   ├── test_demo.py
│   ├── validation_test.py
│   ├── swagger_examples_test.py
│   ├── all_endpoints_test.py
│   └── sample_input.json
```

## 🔧 API Endpoints

### POST `/simulate`

Evaluates tax rules against provided user data and returns applicable deductions.

**Request Body**:

```json
{
  "age": 35,
  "income": 750000,
  "type": "salaried",
  "has_disability": false,
  "is_senior_citizen": false
}
```

**Response**:

```json
{
  "applicable_deductions": [
    {
      "rule_name": "Standard Deduction",
      "deduction_amount": 50000,
      "description": "Basic standard deduction for all taxpayers"
    }
  ],
  "total_deduction": 50000,
  "net_taxable_income": 700000
}
```

## 📋 Rule Structure

Rules are defined in `rules.json` with the following structure:

```json
{
  "version": "1.0.0",
  "rules": [
    {
      "name": "Standard Deduction",
      "condition": {
        "operator": "and",
        "conditions": [{ "operator": "gte", "field": "income", "value": 0 }]
      },
      "effect": { "deduction": 50000 }
    }
  ]
}
```

## 🎨 Technical Highlights

- **Type Safety**: Full type hints and Pydantic validation
- **Extensible**: Easy to add new operators and rule types
- **Production Ready**: Error handling and logging ready
- **Documentation**: Auto-generated API docs with working examples
- **Testing**: Structured for easy unit testing
- **Swagger Integration**: Pre-filled examples and interactive testing

## 🧪 Testing

The project includes a comprehensive test suite in the `tests/` directory:

### **Running Tests**

```bash
# Core functionality test
python tests/test_demo.py

# Validation testing
python tests/validation_test.py

# Swagger examples test
python tests/swagger_examples_test.py

# All endpoints test
python tests/all_endpoints_test.py
```

### **Test Coverage**

- ✅ All API endpoints
- ✅ Validation rules
- ✅ Tax calculation scenarios
- ✅ Error handling
- ✅ Swagger documentation

See `tests/README.md` for detailed testing information.

## 🔮 Future Enhancements

- PDF report generation with ReportLab
- Rule caching and optimization
- Database integration for rule storage
- User authentication and rule management
- Audit trail for rule evaluations
