"""
Pydantic models for tax rule evaluation engine.
Provides data validation and type safety for API requests and responses.
"""

from enum import Enum
from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field, validator


class EmploymentType(str, Enum):
    """Employment type enumeration for tax categorization."""
    SALARIED = "salaried"
    SELF_EMPLOYED = "self_employed"
    BUSINESS = "business"
    FREELANCER = "freelancer"


class TaxSimulationRequest(BaseModel):
    """
    Request model for tax simulation endpoint.
    Validates user input data for tax rule evaluation.
    """
    age: int = Field(..., ge=0, le=120, description="Age of the taxpayer (must be 18-120 years)")
    income: float = Field(..., ge=0, description="Annual income in currency units (₹)")
    type: EmploymentType = Field(..., description="Type of employment (salaried, self_employed, business, freelancer)")
    has_disability: bool = Field(default=False, description="Whether taxpayer has disability (affects deductions)")
    is_senior_citizen: bool = Field(default=False, description="Whether taxpayer is senior citizen (60+ years)")
    medical_expenses: Optional[float] = Field(default=0, ge=0, description="Annual medical expenses (₹)")
    home_loan_interest: Optional[float] = Field(default=0, ge=0, description="Home loan interest paid annually (₹)")
    nps_contribution: Optional[float] = Field(default=0, ge=0, description="NPS contribution amount (₹)")
    
    class Config:
        schema_extra = {
            "example": {
                "age": 35,
                "income": 750000,
                "type": "salaried",
                "has_disability": False,
                "is_senior_citizen": False,
                "medical_expenses": 25000,
                "home_loan_interest": 150000,
                "nps_contribution": 30000
            },
            "examples": {
                "basic_salaried": {
                    "summary": "Basic Salaried Employee",
                    "description": "A typical salaried employee with standard deductions",
                    "value": {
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
                    "value": {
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
                "young_freelancer": {
                    "summary": "Young Freelancer",
                    "description": "A young professional freelancer with age and employment type benefits",
                    "value": {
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
                "self_employed": {
                    "summary": "Self-Employed Professional",
                    "description": "A self-employed individual with business deductions",
                    "value": {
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
                "minimal_data": {
                    "summary": "Minimal Required Data",
                    "description": "Minimum required fields for tax calculation",
                    "value": {
                        "age": 25,
                        "income": 500000,
                        "type": "salaried"
                    }
                }
            }
        }
    
    @validator('age')
    def validate_age_logic(cls, v):
        """Validate age-related logic."""
        if v < 18:
            raise ValueError("Taxpayer must be at least 18 years old")
        return v
    
    @validator('is_senior_citizen')
    def validate_senior_citizen_age(cls, v, values):
        """Validate senior citizen age requirement."""
        if v and 'age' in values and values['age'] < 60:
            raise ValueError("Senior citizen must be 60 years or older")
        return v


class DeductionResult(BaseModel):
    """
    Model representing a single applicable deduction.
    """
    rule_name: str = Field(..., description="Name of the tax rule applied")
    deduction_amount: float = Field(..., ge=0, description="Amount of deduction in currency units")
    description: str = Field(..., description="Description of the deduction rule")
    rule_priority: Optional[int] = Field(default=None, description="Priority order of the rule")


class TaxSimulationResponse(BaseModel):
    """
    Response model for tax simulation endpoint.
    Contains evaluation results and calculated deductions.
    """
    applicable_deductions: List[DeductionResult] = Field(
        default_factory=list, 
        description="List of applicable tax deductions"
    )
    total_deduction: float = Field(..., ge=0, description="Total deduction amount")
    net_taxable_income: float = Field(..., ge=0, description="Income after deductions")
    gross_income: float = Field(..., ge=0, description="Original gross income")
    effective_tax_rate: Optional[float] = Field(None, ge=0, le=100, description="Effective tax rate percentage")
    
    class Config:
        schema_extra = {
            "example": {
                "applicable_deductions": [
                    {
                        "rule_name": "Standard Deduction",
                        "deduction_amount": 50000.0,
                        "description": "Basic standard deduction for all taxpayers",
                        "rule_priority": 100
                    },
                    {
                        "rule_name": "Medical Expenses Deduction",
                        "deduction_amount": 40000.0,
                        "description": "Deduction for medical expenses (up to 40,000)",
                        "rule_priority": 80
                    },
                    {
                        "rule_name": "Home Loan Interest Deduction",
                        "deduction_amount": 200000.0,
                        "description": "Deduction for home loan interest paid",
                        "rule_priority": 75
                    },
                    {
                        "rule_name": "NPS Contribution Deduction",
                        "deduction_amount": 50000.0,
                        "description": "Deduction for NPS contribution (up to 50,000)",
                        "rule_priority": 70
                    }
                ],
                "total_deduction": 340000.0,
                "net_taxable_income": 410000.0,
                "gross_income": 750000.0,
                "effective_tax_rate": 30.0
            }
        }
    
    @validator('net_taxable_income')
    def validate_net_income(cls, v, values):
        """Ensure net income doesn't exceed gross income."""
        if 'gross_income' in values and v > values['gross_income']:
            raise ValueError("Net taxable income cannot exceed gross income")
        return v


class RuleCondition(BaseModel):
    """
    Model for rule condition evaluation.
    Supports nested logical operations.
    """
    operator: str = Field(..., description="Logical operator: and, or, eq, lt, gt, gte, lte, in")
    field: Optional[str] = Field(None, description="Field name to evaluate")
    value: Optional[Union[str, int, float, bool, List[Union[str, int, float, bool]]]] = Field(None, description="Value to compare against (can be list for 'in' operator)")
    conditions: Optional[List['RuleCondition']] = Field(None, description="Nested conditions for and/or operators")


class RuleEffect(BaseModel):
    """
    Model for rule effect/action.
    Defines what happens when a rule condition is met.
    """
    deduction: float = Field(..., ge=0, description="Deduction amount to apply")
    description: Optional[str] = Field(None, description="Description of the rule effect")
    max_limit: Optional[float] = Field(None, description="Maximum limit for this deduction")


class TaxRule(BaseModel):
    """
    Model for individual tax rule definition.
    """
    name: str = Field(..., description="Unique name for the tax rule")
    condition: RuleCondition = Field(..., description="Condition to evaluate")
    effect: RuleEffect = Field(..., description="Effect when condition is met")
    priority: Optional[int] = Field(default=0, description="Priority order for rule evaluation")
    is_active: bool = Field(default=True, description="Whether the rule is currently active")
    version: Optional[str] = Field(None, description="Version of this rule")


class RuleSet(BaseModel):
    """
    Model for complete rule set configuration.
    """
    version: str = Field(..., description="Version of the rule set")
    description: Optional[str] = Field(None, description="Description of the rule set")
    rules: List[TaxRule] = Field(..., description="List of tax rules")
    effective_date: Optional[str] = Field(None, description="Date when rules become effective")
    expiry_date: Optional[str] = Field(None, description="Date when rules expire")


class HealthResponse(BaseModel):
    """
    Response model for health check endpoint.
    """
    status: str = Field(..., description="Service health status")
    rule_engine: str = Field(..., description="Rule engine operational status")
    rule_set: Dict[str, Any] = Field(..., description="Current rule set information")
    
    class Config:
        schema_extra = {
            "example": {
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
        }


class RootResponse(BaseModel):
    """
    Response model for root endpoint.
    """
    message: str = Field(..., description="Service name and description")
    version: str = Field(..., description="API version")
    docs: str = Field(..., description="Link to API documentation")
    health: str = Field(..., description="Link to health check endpoint")
    
    class Config:
        schema_extra = {
            "example": {
                "message": "Tax Rule Evaluation Engine",
                "version": "1.0.0",
                "docs": "/docs",
                "health": "/health"
            }
        }


class RuleReloadResponse(BaseModel):
    """
    Response model for rule reload endpoint.
    """
    message: str = Field(..., description="Reload operation result message")
    summary: Dict[str, Any] = Field(..., description="Updated rule set summary")
    
    class Config:
        schema_extra = {
            "example": {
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
        }


class PDFGenerationResponse(BaseModel):
    """
    Response model for PDF generation endpoint.
    """
    message: str = Field(..., description="PDF generation status message")
    status: str = Field(..., description="Processing status")
    simulation_result: TaxSimulationResponse = Field(..., description="Tax simulation results")
    note: str = Field(..., description="Additional information about PDF generation")
    
    class Config:
        schema_extra = {
            "example": {
                "message": "PDF generation initiated",
                "status": "processing",
                "simulation_result": {
                    "applicable_deductions": [
                        {
                            "rule_name": "Standard Deduction",
                            "deduction_amount": 50000.0,
                            "description": "Basic standard deduction for all taxpayers",
                            "rule_priority": 100
                        }
                    ],
                    "total_deduction": 340000.0,
                    "net_taxable_income": 410000.0,
                    "gross_income": 750000.0,
                    "effective_tax_rate": 30.0
                },
                "note": "PDF generation is a placeholder. Implement with ReportLab for production use."
            }
        }


# Allow forward references for nested conditions
RuleCondition.model_rebuild() 