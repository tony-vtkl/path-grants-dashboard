"""
PATH.org Entity Profile for Grant Matching

Based on research:
- PATH is a 501(c)(3) nonprofit global health organization
- HQ: Seattle, WA
- Budget: ~$300-400M annually
- Staff: 1,600+ globally
- Focus: Health equity, vaccines, maternal health, digital health
"""

from typing import List, Dict
from pydantic import BaseModel

class PathProfile(BaseModel):
    """PATH organization profile for grant eligibility and scoring"""
    
    # Entity Information
    entity_type: str = "nonprofit_501c3"
    organization_name: str = "PATH"
    full_name: str = "Program for Appropriate Technology in Health"
    headquarters: str = "Seattle, WA, USA"
    founded: int = 1977
    
    # Budget Capacity
    annual_budget_min: int = 300_000_000
    annual_budget_max: int = 400_000_000
    grant_capacity_min: int = 100_000
    grant_capacity_max: int = 50_000_000
    grant_sweet_spot_min: int = 1_000_000
    grant_sweet_spot_max: int = 10_000_000
    
    # Focus Areas (primary)
    focus_areas: List[str] = [
        "vaccines_immunization",
        "maternal_newborn_child_health",
        "reproductive_health_family_planning",
        "malaria_vector_control",
        "hiv_aids",
        "tuberculosis",
        "digital_health",
        "health_systems_strengthening",
        "drug_development_diagnostics"
    ]
    
    # Geographic Scope
    geographic_scope: str = "global"
    countries_active: int = 70  # Operations in 70+ countries
    regional_focus: List[str] = [
        "sub_saharan_africa",
        "south_asia",
        "southeast_asia"
    ]
    
    # Major Funders (helps identify likely grant sources)
    major_funders: List[str] = [
        "bill_melinda_gates_foundation",
        "usaid",
        "uk_dfid",
        "world_health_organization",
        "unfpa",
        "global_fund",
        "gavi"
    ]
    
    # Capabilities (for technical alignment)
    capabilities: List[str] = [
        "vaccine_development",
        "clinical_trials",
        "digital_health_platforms",
        "mobile_health",
        "health_data_analytics",
        "supply_chain_management",
        "outbreak_preparedness",
        "implementation_science",
        "policy_advocacy",
        "health_system_design"
    ]
    
    # Semantic Keywords for Matching
    semantic_keywords: Dict[str, List[str]] = {
        "vaccines": ["immunization", "vaccination", "vaccine delivery", "cold chain", "RTS,S", "malaria vaccine"],
        "maternal_health": ["pregnancy", "childbirth", "postpartum", "antenatal", "maternal mortality"],
        "child_health": ["pediatric", "infant", "neonatal", "child survival", "under-five mortality"],
        "reproductive_health": ["family planning", "contraception", "contraceptive", "reproductive rights"],
        "malaria": ["mosquito", "vector control", "artemisinin", "bed nets", "insecticide"],
        "hiv": ["HIV prevention", "antiretroviral", "ARV", "AIDS", "pre-exposure prophylaxis", "PrEP"],
        "tuberculosis": ["TB", "MDR-TB", "tuberculosis treatment", "TB diagnostics"],
        "digital_health": ["mHealth", "mobile health", "electronic health records", "EHR", "health informatics", "telemedicine"],
        "health_systems": ["primary health care", "PHC", "health workforce", "health governance", "universal health coverage", "UHC"],
        "diagnostics": ["point-of-care", "rapid diagnostic tests", "RDT", "laboratory", "biomarker"]
    }
    
    # Eligibility Requirements
    certifications: Dict[str, bool] = {
        "501c3_status": True,
        "sam_registration": False,  # Not required for most international funders
        "fda_approval_capability": True,  # PATH does clinical trials
        "international_operations": True
    }
    
    # Exclusions (grants PATH would NOT pursue)
    exclusions: List[str] = [
        "for_profit_only",
        "domestic_us_only",  # PATH is global, not US-only
        "non_health_sectors",
        "weapons_defense",
        "fossil_fuels"
    ]

# Singleton instance
PATH_PROFILE = PathProfile()
