"""
FastAPI Tax Rule Evaluation Engine

Main application entry point with API endpoints for tax simulation.
"""

import json
import logging
from typing import Any, Dict

from fastapi import BackgroundTasks, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from models import (HealthResponse, PDFGenerationResponse, RootResponse,
                    RuleReloadResponse, TaxSimulationRequest,
                    TaxSimulationResponse)
from rules_engine import RuleEvaluationError, get_rule_engine

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Tax Rule Evaluation Engine",
    description="A dynamic tax rule evaluation engine with configurable deduction rules",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Initialize the rule engine on application startup."""
    try:
        engine = get_rule_engine()
        logger.info("Tax rule engine initialized successfully")
        logger.info(f"Loaded rule set: {engine.get_rule_summary()}")
    except Exception as e:
        logger.error(f"Failed to initialize rule engine: {e}")
        raise


@app.get("/", response_model=RootResponse)
async def root():
    """
    Root endpoint with basic information.
    
    Provides an overview of the Tax Rule Evaluation Engine API.
    
    **Example Response:**
    ```json
    {
      "message": "Tax Rule Evaluation Engine",
      "version": "1.0.0",
      "docs": "/docs",
      "health": "/health"
    }
    ```
    
    **Available Endpoints:**
    - `GET /` - This information page
    - `GET /health` - Service health check
    - `GET /docs` - Interactive API documentation
    - `GET /redoc` - Alternative API documentation
    - `GET /examples` - Sample request data
    - `GET /rules/summary` - Rule set information
    - `POST /simulate` - Tax calculation endpoint
    - `POST /simulate/raw` - Flexible tax calculation
    - `POST /rules/reload` - Reload tax rules
    - `POST /generate-pdf` - Generate PDF reports
    
    **Quick Start:**
    1. Visit `/docs` for interactive documentation
    2. Use `/examples` to get sample data
    3. Test with `/simulate` endpoint
    """
    return {
        "message": "Tax Rule Evaluation Engine",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint.
    
    Returns the current health status of the tax rule engine service.
    Useful for monitoring and load balancer health checks.
    
    **Example Response:**
    ```json
    {
      "status": "healthy",
      "rule_engine": "operational",
      "rule_set": {
        "version": "1.0.0",
        "description": "Tax deduction rules for FY 2024-25",
        "total_rules": 10,
        "active_rules": 10,
        "effective_date": "2024-04-01",
        "expiry_date": "2025-03-31"
      }
    }
    ```
    
    **Status Codes:**
    - `200 OK`: Service is healthy
    - `500 Internal Server Error`: Service is unhealthy
    
    **Use Cases:**
    - Load balancer health checks
    - Monitoring systems
    - Service discovery
    - DevOps automation
    """
    try:
        engine = get_rule_engine()
        summary = engine.get_rule_summary()
        return {
            "status": "healthy",
            "rule_engine": "operational",
            "rule_set": summary
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=500, detail="Service unhealthy")


@app.post("/simulate", response_model=TaxSimulationResponse)
async def simulate_tax(request: TaxSimulationRequest):
    """
    Simulate tax calculations based on user data and applicable rules.
    
    This endpoint evaluates all active tax rules against the provided user data
    and returns applicable deductions along with calculated totals.
    
    **Examples:**
    
    **Basic Salaried Employee:**
    ```json
    {
      "age": 35,
      "income": 750000,
      "type": "salaried",
      "has_disability": false,
      "is_senior_citizen": false,
      "medical_expenses": 25000,
      "home_loan_interest": 150000,
      "nps_contribution": 30000
    }
    ```
    
    **Senior Citizen:**
    ```json
    {
      "age": 65,
      "income": 800000,
      "type": "salaried",
      "has_disability": false,
      "is_senior_citizen": true,
      "medical_expenses": 50000,
      "home_loan_interest": 0,
      "nps_contribution": 50000
    }
    ```
    
    **Young Freelancer:**
    ```json
    {
      "age": 25,
      "income": 450000,
      "type": "freelancer",
      "has_disability": false,
      "is_senior_citizen": false,
      "medical_expenses": 15000,
      "home_loan_interest": 0,
      "nps_contribution": 20000
    }
    ```
    """
    try:
        # Get rule engine instance
        engine = get_rule_engine()
        
        # Convert request to dictionary for rule evaluation
        user_data = request.dict()
        
        # Perform tax simulation
        result = engine.simulate_tax(user_data)
        
        logger.info(f"Tax simulation completed for income: {request.income}")
        logger.info(f"Total deductions: {result.total_deduction}")
        
        return result
        
    except RuleEvaluationError as e:
        logger.error(f"Rule evaluation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in tax simulation: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/simulate/raw")
async def simulate_tax_raw(request_data: Dict[str, Any]):
    """
    Raw tax simulation endpoint that accepts flexible JSON input.
    
    This endpoint is useful for testing with custom data structures
    that may not conform to the strict Pydantic model.
    
    **Examples:**
    
    **Basic Data:**
    ```json
    {
      "age": 30,
      "income": 600000,
      "type": "salaried"
    }
    ```
    
    **Extended Data:**
    ```json
    {
      "age": 45,
      "income": 900000,
      "type": "self_employed",
      "has_disability": false,
      "is_senior_citizen": false,
      "medical_expenses": 30000,
      "home_loan_interest": 120000,
      "nps_contribution": 40000,
      "custom_field": "any_value"
    }
    ```
    
    **Note:** This endpoint bypasses strict validation, so ensure your data is correct.
    """
    try:
        engine = get_rule_engine()
        result = engine.simulate_tax(request_data)
        return result.dict()
    except RuleEvaluationError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error in raw simulation: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/rules/summary")
async def get_rules_summary():
    """
    Get summary information about loaded tax rules.
    
    Returns information about the current rule set including:
    - Version and description
    - Total number of rules
    - Number of active rules
    - Effective and expiry dates
    
    **Example Response:**
    ```json
    {
      "version": "1.0.0",
      "description": "Tax deduction rules for FY 2024-25",
      "total_rules": 10,
      "active_rules": 10,
      "effective_date": "2024-04-01",
      "expiry_date": "2025-03-31"
    }
    ```
    """
    try:
        engine = get_rule_engine()
        return engine.get_rule_summary()
    except Exception as e:
        logger.error(f"Error getting rules summary: {e}")
        raise HTTPException(status_code=500, detail="Failed to get rules summary")


@app.post("/rules/reload", response_model=RuleReloadResponse)
async def reload_rules():
    """
    Reload tax rules from the JSON file.
    
    This endpoint allows you to reload the tax rules without restarting the application.
    Useful for updating rules in production environments.
    
    **Example Response:**
    ```json
    {
      "message": "Rules reloaded successfully",
      "summary": {
        "version": "1.0.0",
        "description": "Tax deduction rules for FY 2024-25",
        "total_rules": 10,
        "active_rules": 10,
        "effective_date": "2024-04-01",
        "expiry_date": "2025-03-31"
      }
    }
    ```
    
    **Use Cases:**
    - Update tax rules without downtime
    - Apply new rule versions
    - Fix rule configuration issues
    """
    try:
        engine = get_rule_engine()
        engine.reload_rules()
        return {
            "message": "Rules reloaded successfully",
            "summary": engine.get_rule_summary()
        }
    except Exception as e:
        logger.error(f"Error reloading rules: {e}")
        raise HTTPException(status_code=500, detail="Failed to reload rules")


@app.post("/generate-pdf", response_model=PDFGenerationResponse)
async def generate_pdf_report(
    request: TaxSimulationRequest,
    background_tasks: BackgroundTasks
):
    """
    Generate PDF tax report (placeholder implementation).
    
    This endpoint demonstrates how PDF generation could be integrated
    using ReportLab or similar libraries.
    
    **Examples:**
    
    **Basic Report:**
    ```json
    {
      "age": 35,
      "income": 750000,
      "type": "salaried",
      "has_disability": false,
      "is_senior_citizen": false,
      "medical_expenses": 25000,
      "home_loan_interest": 150000,
      "nps_contribution": 30000
    }
    ```
    
    **Example Response:**
    ```json
    {
      "message": "PDF generation initiated",
      "status": "processing",
      "simulation_result": {
        "applicable_deductions": [...],
        "total_deduction": 340000.0,
        "net_taxable_income": 410000.0,
        "gross_income": 750000.0,
        "effective_tax_rate": 30.0
      },
      "note": "PDF generation is a placeholder. Implement with ReportLab for production use."
    }
    ```
    
    **Future Implementation:**
    - PDF report with detailed breakdown
    - Tax calculation summary
    - Applicable rules explanation
    - Professional formatting
    """
    try:
        # Perform tax simulation first
        engine = get_rule_engine()
        user_data = request.dict()
        result = engine.simulate_tax(user_data)
        
        # TODO: Implement PDF generation using ReportLab
        # Example structure:
        # from reportlab.pdfgen import canvas
        # from reportlab.lib.pagesizes import letter
        # 
        # def generate_pdf_report(result: TaxSimulationResponse, user_data: Dict):
        #     filename = f"tax_report_{user_data.get('income', 'unknown')}.pdf"
        #     c = canvas.Canvas(filename, pagesize=letter)
        #     # Add content to PDF
        #     c.drawString(100, 750, f"Tax Report for Income: {user_data.get('income')}")
        #     c.drawString(100, 730, f"Total Deductions: {result.total_deduction}")
        #     c.save()
        #     return filename
        
        # For now, return a placeholder response
        return {
            "message": "PDF generation initiated",
            "status": "processing",
            "simulation_result": result.dict(),
            "note": "PDF generation is a placeholder. Implement with ReportLab for production use."
        }
        
    except Exception as e:
        logger.error(f"Error generating PDF report: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate PDF report")


@app.get("/examples")
async def get_example_requests():
    """
    Get example request data for testing the API.
    
    These examples demonstrate different taxpayer scenarios and can be used
    directly in the /simulate endpoint for testing.
    """
    examples = {
        "basic_salaried": {
            "summary": "Basic Salaried Employee",
            "description": "A typical salaried employee with standard deductions",
            "data": {
                "age": 35,
                "income": 750000,
                "type": "salaried",
                "has_disability": False,
                "is_senior_citizen": False,
                "medical_expenses": 25000,
                "home_loan_interest": 150000,
                "nps_contribution": 30000
            }
        },
        "senior_citizen": {
            "summary": "Senior Citizen",
            "description": "A senior citizen (65+) with additional age-based deductions",
            "data": {
                "age": 65,
                "income": 800000,
                "type": "salaried",
                "has_disability": False,
                "is_senior_citizen": True,
                "medical_expenses": 50000,
                "home_loan_interest": 0,
                "nps_contribution": 50000
            }
        },
        "self_employed": {
            "summary": "Self-Employed Professional",
            "description": "A self-employed individual with business deductions",
            "data": {
                "age": 42,
                "income": 1200000,
                "type": "self_employed",
                "has_disability": False,
                "is_senior_citizen": False,
                "medical_expenses": 35000,
                "home_loan_interest": 200000,
                "nps_contribution": 50000
            }
        },
        "young_freelancer": {
            "summary": "Young Freelancer",
            "description": "A young professional freelancer with age and employment type benefits",
            "data": {
                "age": 25,
                "income": 450000,
                "type": "freelancer",
                "has_disability": False,
                "is_senior_citizen": False,
                "medical_expenses": 15000,
                "home_loan_interest": 0,
                "nps_contribution": 20000
            }
        },
        "minimal_data": {
            "summary": "Minimal Required Data",
            "description": "Minimum required fields for tax calculation",
            "data": {
                "age": 25,
                "income": 500000,
                "type": "salaried"
            }
        }
    }
    
    return {
        "examples": examples,
        "usage": "Use the 'data' field from any example as request body for the /simulate endpoint",
        "note": "All examples are validated and will work correctly with the API"
    }


# Error handlers
@app.exception_handler(RuleEvaluationError)
async def rule_evaluation_exception_handler(request, exc):
    """Handle rule evaluation errors."""
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc), "error_type": "rule_evaluation_error"}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error_type": "general_error"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 