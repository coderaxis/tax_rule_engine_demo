"""
Tax Rule Evaluation Engine

Core logic for evaluating tax rules against user data.
Supports complex nested conditions with logical operators.
"""

import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from models import (DeductionResult, RuleCondition, RuleSet, TaxRule,
                    TaxSimulationResponse)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RuleEvaluationError(Exception):
    """Custom exception for rule evaluation errors."""
    pass


class TaxRuleEngine:
    """
    Core engine for evaluating tax rules against user data.
    
    Supports complex nested conditions with logical operators:
    - and, or: Logical operators for combining conditions
    - eq, lt, gt, gte, lte: Comparison operators
    """
    
    def __init__(self, rules_file: str = "rules.json"):
        """
        Initialize the rule engine with rules from JSON file.
        
        Args:
            rules_file: Path to the JSON file containing rule definitions
        """
        self.rules_file = Path(rules_file)
        self.rule_set = self._load_rules()
        logger.info(f"Loaded {len(self.rule_set.rules)} rules from {rules_file}")
    
    def _load_rules(self) -> RuleSet:
        """
        Load rules from JSON file and validate structure.
        
        Returns:
            RuleSet: Validated rule set configuration
            
        Raises:
            RuleEvaluationError: If rules file is invalid or missing
        """
        try:
            if not self.rules_file.exists():
                raise RuleEvaluationError(f"Rules file not found: {self.rules_file}")
            
            with open(self.rules_file, 'r', encoding='utf-8') as f:
                rules_data = json.load(f)
            
            # Validate and parse rules using Pydantic
            rule_set = RuleSet(**rules_data)
            logger.info(f"Successfully loaded rule set version: {rule_set.version}")
            return rule_set
            
        except json.JSONDecodeError as e:
            raise RuleEvaluationError(f"Invalid JSON in rules file: {e}")
        except Exception as e:
            raise RuleEvaluationError(f"Error loading rules: {e}")
    
    def _evaluate_condition(self, condition: RuleCondition, user_data: Dict[str, Any]) -> bool:
        """
        Recursively evaluate a rule condition against user data.
        
        Args:
            condition: RuleCondition to evaluate
            user_data: Dictionary containing user input data
            
        Returns:
            bool: True if condition is met, False otherwise
        """
        operator = condition.operator.lower()
        
        # Handle logical operators (and, or)
        if operator in ['and', 'or']:
            if not condition.conditions:
                logger.warning(f"Logical operator '{operator}' has no conditions")
                return False
            
            results = [self._evaluate_condition(cond, user_data) for cond in condition.conditions]
            
            if operator == 'and':
                return all(results)
            elif operator == 'or':
                return any(results)
        
        # Handle comparison operators
        elif operator in ['eq', 'lt', 'gt', 'gte', 'lte', 'in']:
            if condition.field is None or condition.value is None:
                logger.warning(f"Comparison operator '{operator}' missing field or value")
                return False
            
            # Get field value from user data
            field_value = user_data.get(condition.field)
            if field_value is None:
                logger.warning(f"Field '{condition.field}' not found in user data")
                return False
            
            # Perform comparison
            try:
                if operator == 'eq':
                    return field_value == condition.value
                elif operator == 'lt':
                    return field_value < condition.value
                elif operator == 'gt':
                    return field_value > condition.value
                elif operator == 'gte':
                    return field_value >= condition.value
                elif operator == 'lte':
                    return field_value <= condition.value
                elif operator == 'in':
                    # Handle 'in' operator for checking if field value is in a list
                    if isinstance(condition.value, list):
                        return field_value in condition.value
                    else:
                        logger.warning("'in' operator requires a list value")
                        return False
            except TypeError as e:
                logger.error(f"Type error in comparison: {e}")
                return False
        
        else:
            logger.warning(f"Unknown operator: {operator}")
            return False
    
    def evaluate_rules(self, user_data: Dict[str, Any]) -> List[DeductionResult]:
        """
        Evaluate all active rules against user data.
        
        Args:
            user_data: Dictionary containing user input data
            
        Returns:
            List[DeductionResult]: List of applicable deductions
        """
        applicable_deductions = []
        
        # Sort rules by priority (higher priority first)
        sorted_rules = sorted(
            self.rule_set.rules, 
            key=lambda x: x.priority or 0, 
            reverse=True
        )
        
        for rule in sorted_rules:
            if not rule.is_active:
                logger.debug(f"Skipping inactive rule: {rule.name}")
                continue
            
            try:
                # Evaluate rule condition
                if self._evaluate_condition(rule.condition, user_data):
                    # Calculate deduction amount (apply limits if specified)
                    deduction_amount = rule.effect.deduction
                    if rule.effect.max_limit:
                        deduction_amount = min(deduction_amount, rule.effect.max_limit)
                    
                    # Create deduction result
                    deduction = DeductionResult(
                        rule_name=rule.name,
                        deduction_amount=deduction_amount,
                        description=rule.effect.description or f"Standard deduction for {rule.name}",
                        rule_priority=rule.priority
                    )
                    
                    applicable_deductions.append(deduction)
                    logger.info(f"Applied rule '{rule.name}': {deduction_amount}")
                
            except Exception as e:
                logger.error(f"Error evaluating rule '{rule.name}': {e}")
                continue
        
        return applicable_deductions
    
    def simulate_tax(self, user_data: Dict[str, Any]) -> TaxSimulationResponse:
        """
        Perform complete tax simulation with rule evaluation.
        
        Args:
            user_data: Dictionary containing user input data
            
        Returns:
            TaxSimulationResponse: Complete simulation results
        """
        try:
            # Evaluate all applicable rules
            applicable_deductions = self.evaluate_rules(user_data)
            
            # Calculate totals
            gross_income = user_data.get('income', 0)
            total_deduction = sum(deduction.deduction_amount for deduction in applicable_deductions)
            net_taxable_income = max(0, gross_income - total_deduction)
            
            # Calculate effective tax rate (simplified calculation)
            effective_tax_rate = None
            if gross_income > 0:
                # This is a placeholder - in real implementation, you'd calculate actual tax
                effective_tax_rate = min(30, (total_deduction / gross_income) * 100)
            
            return TaxSimulationResponse(
                applicable_deductions=applicable_deductions,
                total_deduction=total_deduction,
                net_taxable_income=net_taxable_income,
                gross_income=gross_income,
                effective_tax_rate=effective_tax_rate
            )
            
        except Exception as e:
            logger.error(f"Error in tax simulation: {e}")
            raise RuleEvaluationError(f"Tax simulation failed: {e}")
    
    def reload_rules(self) -> None:
        """
        Reload rules from the JSON file.
        Useful for updating rules without restarting the application.
        """
        logger.info("Reloading rules from file...")
        self.rule_set = self._load_rules()
        logger.info("Rules reloaded successfully")
    
    def get_rule_summary(self) -> Dict[str, Any]:
        """
        Get summary information about loaded rules.
        
        Returns:
            Dict containing rule set information
        """
        return {
            "version": self.rule_set.version,
            "description": self.rule_set.description,
            "total_rules": len(self.rule_set.rules),
            "active_rules": len([r for r in self.rule_set.rules if r.is_active]),
            "effective_date": self.rule_set.effective_date,
            "expiry_date": self.rule_set.expiry_date
        }


# Global rule engine instance
_rule_engine: Optional[TaxRuleEngine] = None


def get_rule_engine() -> TaxRuleEngine:
    """
    Get or create the global rule engine instance.
    
    Returns:
        TaxRuleEngine: Singleton rule engine instance
    """
    global _rule_engine
    if _rule_engine is None:
        _rule_engine = TaxRuleEngine()
    return _rule_engine


def reset_rule_engine() -> None:
    """Reset the global rule engine instance (useful for testing)."""
    global _rule_engine
    _rule_engine = None 