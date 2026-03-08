"""Sample grant data for testing the dashboard"""

SAMPLE_GRANTS = [
    {
        "id": "HHS-CDC-2026-001",
        "title": "Global Malaria Vector Control Innovation Fund",
        "funder": "CDC",
        "agency": "Centers for Disease Control and Prevention",
        "amount_min": 2_000_000,
        "amount_max": 5_000_000,
        "deadline": "2026-04-15",
        "posted_date": "2026-02-01",
        "focus_area": "malaria_vector_control",
        "description": "Funding for innovative approaches to mosquito control and malaria prevention in Sub-Saharan Africa. Priority for scalable interventions combining traditional vector control with novel technologies.",
        "eligibility": "501(c)(3) nonprofits with demonstrated track record in malaria intervention programs",
        "match_score": 95,
        "match_reasons": [
            "Perfect alignment with PATH's malaria program",
            "Geographic focus matches PATH's operational regions",
            "Budget within PATH's sweet spot range",
            "PATH has proven track record with malaria vaccine rollout"
        ]
    },
    {
        "id": "GATES-2026-DH-002",
        "title": "Digital Health Platforms for Maternal and Child Health",
        "funder": "Bill & Melinda Gates Foundation",
        "agency": "Gates Foundation",
        "amount_min": 5_000_000,
        "amount_max": 15_000_000,
        "deadline": "2026-05-30",
        "posted_date": "2026-01-15",
        "focus_area": "digital_health",
        "description": "Supporting development and deployment of digital health solutions that improve maternal and child health outcomes in low-resource settings. Focus on mobile health, electronic immunization registries, and health worker decision support tools.",
        "eligibility": "Global health nonprofits with digital health expertise and field implementation capacity",
        "match_score": 98,
        "match_reasons": [
            "Gates Foundation is PATH's largest funder",
            "Combines two PATH focus areas: digital health + maternal/child health",
            "PATH has existing digital health platforms deployable",
            "Large award size matches PATH's capacity"
        ]
    },
    {
        "id": "USAID-GH-2026-003",
        "title": "TB Diagnostics and Treatment Access in South Asia",
        "funder": "USAID",
        "agency": "U.S. Agency for International Development",
        "amount_min": 3_000_000,
        "amount_max": 8_000_000,
        "deadline": "2026-06-15",
        "posted_date": "2026-02-20",
        "focus_area": "tuberculosis",
        "description": "Improving tuberculosis diagnostic capabilities and treatment access in India, Bangladesh, and Pakistan. Emphasis on rapid diagnostic tests, drug-resistant TB management, and community-based care models.",
        "eligibility": "International NGOs with TB program experience in target countries",
        "match_score": 92,
        "match_reasons": [
            "USAID is a major PATH funder",
            "South Asia is a PATH regional focus area",
            "PATH has established TB diagnostic programs",
            "Budget aligns with PATH's grant capacity"
        ]
    },
    {
        "id": "GAVI-2026-IMM-004",
        "title": "Vaccine Cold Chain Monitoring and Data Systems",
        "funder": "Gavi",
        "agency": "Gavi, the Vaccine Alliance",
        "amount_min": 1_500_000,
        "amount_max": 4_000_000,
        "deadline": "2026-04-30",
        "posted_date": "2026-01-10",
        "focus_area": "vaccines_immunization",
        "description": "Technology solutions for real-time vaccine cold chain monitoring and electronic immunization data systems. Focus on Sub-Saharan Africa and Southeast Asia with scalability requirements.",
        "eligibility": "Organizations with immunization program experience and technology implementation capacity",
        "match_score": 94,
        "match_reasons": [
            "Gavi is a key PATH partner",
            "Perfect fit for PATH's vaccine + digital health expertise",
            "Geographic scope matches PATH operations",
            "PATH has deployed similar systems previously"
        ]
    },
    {
        "id": "WHO-2026-RH-005",
        "title": "Contraceptive Innovation and Family Planning Access",
        "funder": "WHO / UNFPA",
        "agency": "World Health Organization",
        "amount_min": 2_500_000,
        "amount_max": 6_000_000,
        "deadline": "2026-07-15",
        "posted_date": "2026-03-01",
        "focus_area": "reproductive_health_family_planning",
        "description": "Development and introduction of innovative contraceptive technologies and delivery models to improve family planning access in low-resource settings. Priority for long-acting reversible contraceptives (LARCs).",
        "eligibility": "Global health organizations with reproductive health programs and product development capacity",
        "match_score": 93,
        "match_reasons": [
            "WHO/UNFPA are PATH's key partners",
            "PATH has active contraceptive innovation program",
            "Matches PATH's product development capabilities",
            "Geographic and technical fit"
        ]
    },
    {
        "id": "NSF-BIO-2026-006",
        "title": "Biosensor Development for Infectious Disease Detection",
        "funder": "NSF",
        "agency": "National Science Foundation",
        "amount_min": 500_000,
        "amount_max": 2_000_000,
        "deadline": "2026-05-01",
        "posted_date": "2026-02-10",
        "focus_area": "drug_development_diagnostics",
        "description": "Research and development of novel biosensor technologies for rapid detection of infectious diseases in field settings. Focus on point-of-care diagnostic applications.",
        "eligibility": "Research organizations and nonprofits with R&D capabilities",
        "match_score": 85,
        "match_reasons": [
            "PATH has strong R&D and diagnostics expertise",
            "Point-of-care focus aligns with PATH's work",
            "Budget within PATH's capacity range",
            "Somewhat outside PATH's usual funders (NSF vs. USAID/Gates)"
        ]
    },
    {
        "id": "DOE-ENERGY-2026-007",
        "title": "Renewable Energy for Rural Healthcare Facilities",
        "funder": "DOE",
        "agency": "Department of Energy",
        "amount_min": 1_000_000,
        "amount_max": 3_000_000,
        "deadline": "2026-04-20",
        "posted_date": "2026-01-25",
        "focus_area": "health_systems_strengthening",
        "description": "Solar and renewable energy solutions for rural healthcare facilities in developing countries. Focus on vaccine cold chain power and clinic electrification.",
        "eligibility": "Nonprofits with international development experience",
        "match_score": 72,
        "match_reasons": [
            "Indirect fit - energy for health systems",
            "PATH works on cold chain (vaccine storage needs power)",
            "DOE not a typical PATH funder",
            "Would require new partnership for energy expertise"
        ]
    },
    {
        "id": "NIH-NIMH-2026-008",
        "title": "Mental Health Interventions in Low-Income Countries",
        "funder": "NIH",
        "agency": "National Institutes of Health",
        "amount_min": 1_500_000,
        "amount_max": 4_500_000,
        "deadline": "2026-06-30",
        "posted_date": "2026-02-15",
        "focus_area": "health_systems_strengthening",
        "description": "Evidence-based mental health interventions for low-income countries. Focus on community-based models and integration with primary health care.",
        "eligibility": "Research institutions and global health organizations",
        "match_score": 68,
        "match_reasons": [
            "Mental health is not PATH's core focus area",
            "Could align with health systems strengthening",
            "Budget appropriate but low strategic fit",
            "Would require building new program capacity"
        ]
    }
]
