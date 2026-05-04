from __future__ import annotations

from typing import Dict, List


BIS_STANDARDS: List[Dict[str, object]] = [
    {
        "id": "IS 269",
        "title": "Ordinary Portland Cement",
        "category_key": "cement",
        "category_label": "Cement",
        "description": "Specification for ordinary Portland cement used in general-purpose construction.",
        "keywords": [
            "cement",
            "opc",
            "portland",
            "clinker",
            "mortar",
            "binding",
            "construction",
            "general",
        ],
        "default_explanation": "Best fit when the product description points to standard cement for broad civil construction use.",
    },
    {
        "id": "IS 8112",
        "title": "43 Grade Ordinary Portland Cement",
        "category_key": "cement",
        "category_label": "Cement",
        "description": "Covers 43 grade OPC commonly used in buildings, plastering, and masonry works.",
        "keywords": [
            "cement",
            "opc",
            "43",
            "grade",
            "masonry",
            "plaster",
            "residential",
            "construction",
        ],
        "default_explanation": "Relevant for medium-strength building applications where 43 grade OPC is typically specified.",
    },
    {
        "id": "IS 12269",
        "title": "53 Grade Ordinary Portland Cement",
        "category_key": "cement",
        "category_label": "Cement",
        "description": "Defines requirements for 53 grade OPC used in high-strength structural concrete works.",
        "keywords": [
            "cement",
            "opc",
            "53",
            "grade",
            "high",
            "strength",
            "structural",
            "concrete",
        ],
        "default_explanation": "Useful when the product hints at higher-strength cement needs for structural or commercial projects.",
    },
    {
        "id": "IS 1786",
        "title": "High Strength Deformed Steel Bars and Wires for Concrete Reinforcement",
        "category_key": "steel",
        "category_label": "Steel",
        "description": "Applies to TMT bars and reinforcement steel used in RCC structures.",
        "keywords": [
            "steel",
            "tmt",
            "bars",
            "rebar",
            "reinforcement",
            "rcc",
            "wire",
            "construction",
        ],
        "default_explanation": "Recommended when the product resembles TMT bars, rebar, or reinforcement material for concrete structures.",
    },
    {
        "id": "IS 2062",
        "title": "Hot Rolled Medium and High Tensile Structural Steel",
        "category_key": "steel",
        "category_label": "Steel",
        "description": "Specification for structural steel used in fabrication, frames, and industrial sections.",
        "keywords": [
            "steel",
            "structural",
            "rolled",
            "beam",
            "plate",
            "fabrication",
            "frame",
            "industrial",
        ],
        "default_explanation": "Strong match for structural steel products such as sections, plates, beams, and fabricated members.",
    },
    {
        "id": "IS 432 (Part 1)",
        "title": "Mild Steel and Medium Tensile Steel Bars",
        "category_key": "steel",
        "category_label": "Steel",
        "description": "Covers mild steel and medium tensile bars used for reinforcement purposes.",
        "keywords": [
            "steel",
            "bars",
            "mild",
            "tensile",
            "reinforcement",
            "rod",
            "construction",
        ],
        "default_explanation": "Useful when the input refers to basic steel bars or reinforcement products beyond TMT-specific language.",
    },
    {
        "id": "IS 800",
        "title": "General Construction in Steel - Code of Practice",
        "category_key": "steel",
        "category_label": "Steel",
        "description": "Code of practice for design, fabrication, and erection of steel structures.",
        "keywords": [
            "steel",
            "structure",
            "design",
            "fabrication",
            "erection",
            "construction",
            "frame",
        ],
        "default_explanation": "Helpful for general steel construction scenarios where design and structural practice are important.",
    },
    {
        "id": "IS 456",
        "title": "Plain and Reinforced Concrete - Code of Practice",
        "category_key": "concrete_aggregates",
        "category_label": "Concrete & Aggregates",
        "description": "Provides guidelines for plain and reinforced concrete design and execution.",
        "keywords": [
            "concrete",
            "rcc",
            "plain",
            "reinforced",
            "mix",
            "design",
            "slab",
            "column",
        ],
        "default_explanation": "Recommended for concrete-related inputs involving RCC work, slabs, columns, or general concrete practice.",
    },
    {
        "id": "IS 383",
        "title": "Coarse and Fine Aggregate for Concrete",
        "category_key": "concrete_aggregates",
        "category_label": "Concrete & Aggregates",
        "description": "Specification for natural and manufactured aggregates used in concrete.",
        "keywords": [
            "aggregate",
            "aggregates",
            "sand",
            "coarse",
            "fine",
            "stone",
            "crushed",
            "crusher",
            "ready",
            "mix",
            "concrete",
        ],
        "default_explanation": "Relevant when the description points to sand, stone, or coarse/fine aggregates for concrete production.",
    },
    {
        "id": "IS 2386",
        "title": "Methods of Test for Aggregates for Concrete",
        "category_key": "concrete_aggregates",
        "category_label": "Concrete & Aggregates",
        "description": "Defines methods for testing physical and mechanical properties of aggregates.",
        "keywords": [
            "aggregate",
            "aggregates",
            "testing",
            "sieve",
            "impact",
            "crushing",
            "water",
            "concrete",
        ],
        "default_explanation": "A strong fit when the use case is aggregate quality checks, testing, grading, or validation.",
    },
]


CATEGORY_KEYWORDS = {
    "cement": {
        "cement",
        "opc",
        "portland",
        "clinker",
        "mortar",
        "binder",
        "binding",
        "grade",
    },
    "steel": {
        "steel",
        "tmt",
        "rebar",
        "bars",
        "beam",
        "plate",
        "structural",
        "reinforcement",
        "fabrication",
        "frame",
        "rod",
    },
    "concrete_aggregates": {
        "concrete",
        "aggregate",
        "aggregates",
        "sand",
        "coarse",
        "fine",
        "rcc",
        "testing",
        "stone",
        "gravel",
        "crusher",
        "mix",
    },
}


CATEGORY_HINTS = {
    "cement": ["cement", "opc", "grade", "portland"],
    "steel": ["steel", "tmt", "reinforcement", "structural"],
    "concrete_aggregates": ["concrete", "aggregate", "testing", "mix"],
}


CATEGORY_PRIORITY = ["cement", "steel", "concrete_aggregates"]


def build_vocabulary() -> List[str]:
    vocab = set()
    for record in BIS_STANDARDS:
        vocab.update(record["keywords"])
    for keywords in CATEGORY_KEYWORDS.values():
        vocab.update(keywords)
    return sorted(vocab)
