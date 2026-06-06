"""
Medical Data Extractor - Extracts medical information using LLM
Specifically designed for medical documents with healthcare data
"""

import os
import json
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class MedicalDataExtractor:
    """Extracts structured medical data from PDF text using OpenAI."""
    
    # Medical extraction schema - these are the fields we extract
    MEDICAL_SCHEMA = {
        "patient_name": "Full name of the patient",
        "date_of_birth": "Patient's date of birth (DOB)",
        "date_of_service": "Date the service was provided (DOS)",
        "clinical_note_number": "Clinical Note number or CN",
        "insurance_provider": "Name of insurance company",
        "insurance_id": "Insurance policy number or ID",
        "member_id": "Member ID number",
        "service_type": "Type of medical service (visit, consultation, procedure, etc)",
        "provider_name": "Name of the healthcare provider/doctor",
        "diagnosis_codes": "ICD-10 codes or diagnosis codes if present",
        "procedures": "Medical procedures performed",
        "provider_npi": "National Provider Identifier (NPI)",
        "facility_name": "Name of medical facility",
        "total_charges": "Total charges or cost",
    }
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4"):
        """Initialize the medical data extractor."""
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY not provided and not in environment")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
    
    def extract_medical_data(
        self,
        text: str,
        custom_fields: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Extract medical data from text using LLM.
        
        Args:
            text: The document text to extract from
            custom_fields: Optional additional fields to extract
        
        Returns:
            Dictionary with extracted medical data
        """
        
        # Combine standard schema with custom fields
        schema = self.MEDICAL_SCHEMA.copy()
        if custom_fields:
            schema.update(custom_fields)
        
        # Build the extraction prompt
        fields_description = "\n".join(
            [f"- {field}: {description}" for field, description in schema.items()]
        )
        
        prompt = f"""You are a medical document data extraction specialist.
Extract the following information from this medical document:

{fields_description}

IMPORTANT INSTRUCTIONS:
1. Return ONLY valid JSON with these exact keys
2. If a field is not found in the document, use null (not "N/A" or empty string)
3. Extract dates in YYYY-MM-DD format when possible
4. For names, extract the full name as written in the document
5. For numbers (ID, codes), extract exactly as shown
6. If multiple values exist for one field, return as an array
7. Be precise - don't guess or infer data that isn't clearly stated

Medical Document Text:
---
{text}
---

Return the extracted data as valid JSON:"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a medical document data extraction assistant. Extract medical information accurately and return it as valid JSON. Only extract data that is explicitly stated in the document."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.1,  # Very low for consistency
                response_format={"type": "json_object"}
            )
            
            result_text = response.choices[0].message.content
            extracted_data = json.loads(result_text)
            
            return {
                "success": True,
                "data": extracted_data,
                "tokens_used": response.usage.total_tokens,
                "model": self.model
            }
        
        except json.JSONDecodeError as e:
            return {
                "success": False,
                "error": f"Failed to parse response as JSON: {str(e)}",
                "data": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "data": None
            }
    
    def validate_extracted_data(self, data: Dict) -> Dict[str, Any]:
        """
        Validate and clean extracted medical data.
        
        Returns:
            Dictionary with validation results
        """
        validation_issues = []
        cleaned_data = {}
        
        for key, value in data.items():
            # Check for null/empty values
            if value is None or value == "" or value == "null":
                cleaned_data[key] = None
                validation_issues.append(f"⚠️ {key}: Not found in document")
            else:
                cleaned_data[key] = value
        
        return {
            "cleaned_data": cleaned_data,
            "issues": validation_issues,
            "completeness": (len([v for v in cleaned_data.values() if v]) / len(cleaned_data)) * 100
        }
