"""Research Data Integration Module - Comprehensive Knowledge Base"""
from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)


class ResearchDataProvider:
    """
    Comprehensive provider for research data across all domains:
    - Society & Culture
    - History & Great Leaders/Fighters
    - Wars & Conflicts
    - Economics & Finance
    - Companies & Business
    - Science & Technology
    - Biology & Nature
    - General Knowledge
    """
    
    # ============================================================
    # SOCIETY & CULTURE KNOWLEDGE BASE
    # ============================================================
    
    SOCIETY_TOPICS = {
        "civilizations": [
            {
                "name": "Ancient Egypt",
                "period": "3100 BCE - 30 BCE",
                "key_features": [
                    "Pyramids and monumental architecture",
                    "Advanced mathematics and astronomy",
                    "Hieroglyphic writing system",
                    "Complex government structure",
                    "Religious systems and pharaohs"
                ],
                "notable_rulers": ["Khufu", "Ramesses II", "Cleopatra"],
                "cultural_impact": "Foundation of Western architecture and mathematics"
            },
            {
                "name": "Ancient Rome",
                "period": "753 BCE - 476 CE",
                "key_features": [
                    "Republic and Empire systems",
                    "Roman law and governance",
                    "Infrastructure (roads, aqueducts, coliseums)",
                    "Military innovations",
                    "Latin language and literature"
                ],
                "notable_rulers": ["Julius Caesar", "Augustus", "Marcus Aurelius"],
                "cultural_impact": "Legal systems, engineering, literature, political structures"
            },
            {
                "name": "Ancient Greece",
                "period": "800 BCE - 146 BCE",
                "key_features": [
                    "Democracy (Athens)",
                    "Philosophy and logic",
                    "Mathematics and geometry",
                    "Theatre and dramatic arts",
                    "Olympic Games"
                ],
                "notable_figures": ["Socrates", "Plato", "Aristotle", "Homer"],
                "cultural_impact": "Philosophy, democracy, scientific method, arts"
            }
        ],
        "world_wonders": [
            "Great Pyramid of Giza",
            "Hanging Gardens of Babylon",
            "Temple of Zeus at Olympia",
            "Colossus of Rhodes",
            "Lighthouse of Alexandria",
            "Mausoleum at Halicarnassus",
            "Statue of Christ the Redeemer (modern)"
        ]
    }
    
    # ============================================================
    # HISTORY & GREAT LEADERS/FIGHTERS
    # ============================================================
    
    GREAT_LEADERS = {
        "military_commanders": [
            {
                "name": "Alexander the Great",
                "era": "356-323 BCE",
                "empire": "Macedonian Empire",
                "achievements": [
                    "Conquered Persian Empire",
                    "Spread Greek culture across Asia",
                    "Created largest empire of ancient world",
                    "Undefeated in battle"
                ],
                "impact": "Hellenization of Middle East, founder of Alexandria"
            },
            {
                "name": "Napoleon Bonaparte",
                "era": "1769-1821",
                "empire": "French Empire",
                "achievements": [
                    "Military genius and reformer",
                    "Napoleonic Code",
                    "Conquered much of Europe",
                    "Influenced modern military strategy"
                ],
                "impact": "Modernized European institutions, military tactics"
            },
            {
                "name": "Julius Caesar",
                "era": "100-44 BCE",
                "empire": "Roman Republic/Empire",
                "achievements": [
                    "Conquered Gaul",
                    "Crossed the Rubicon",
                    "Reformed Roman calendar",
                    "Expanded Roman territories"
                ],
                "impact": "Transformation of Roman government"
            }
        ],
        "political_leaders": [
            {
                "name": "Abraham Lincoln",
                "era": "1809-1865",
                "country": "United States",
                "achievements": [
                    "Preserved the Union",
                    "Emancipation Proclamation",
                    "Abolished slavery",
                    "Led through Civil War"
                ]
            },
            {
                "name": "Mahatma Gandhi",
                "era": "1869-1948",
                "country": "India",
                "achievements": [
                    "Non-violent resistance",
                    "Led Indian independence",
                    "Civil disobedience movements",
                    "Inspired global peace movements"
                ]
            }
        ]
    }
    
    # ============================================================
    # WARS & CONFLICTS KNOWLEDGE BASE
    # ============================================================
    
    WARS = {
        "ancient_wars": [
            {
                "name": "Trojan War",
                "period": "1194-1184 BCE (legendary)",
                "belligerents": ["Greek city-states", "Troy"],
                "significance": "Literature, cultural impact, legendary history"
            },
            {
                "name": "Persian Wars",
                "period": "499-449 BCE",
                "belligerents": ["Greek city-states", "Persian Empire"],
                "key_battles": ["Battle of Marathon (490 BCE)", "Thermopylae (480 BCE)", "Salamis (480 BCE)"],
                "outcome": "Greek victory, preserved Greek independence"
            }
        ],
        "modern_wars": [
            {
                "name": "World War I",
                "period": "1914-1918",
                "key_nations": ["British Empire", "France", "Russia", "Germany", "Austria-Hungary"],
                "deaths": "~20 million",
                "impact": "End of empires, League of Nations, modern warfare"
            },
            {
                "name": "World War II",
                "period": "1939-1945",
                "key_nations": ["Allies (USA, UK, USSR)", "Axis (Germany, Japan, Italy)"],
                "deaths": "~70 million",
                "impact": "United Nations, nuclear age, Cold War"
            }
        ]
    }
    
    # ============================================================
    # ECONOMICS & FINANCE KNOWLEDGE BASE
    # ============================================================
    
    ECONOMICS = {
        "major_economies": [
            {
                "country": "United States",
                "gdp_trillions": 28.5,
                "gdp_ranking": 1,
                "key_sectors": ["Technology", "Finance", "Manufacturing", "Services"],
                "major_companies": ["Apple", "Microsoft", "Google", "Amazon"]
            },
            {
                "country": "China",
                "gdp_trillions": 17.9,
                "gdp_ranking": 2,
                "key_sectors": ["Manufacturing", "Technology", "Exports", "Construction"],
                "major_companies": ["Alibaba", "Tencent", "Baidu"]
            },
            {
                "country": "Japan",
                "gdp_trillions": 4.2,
                "gdp_ranking": 3,
                "key_sectors": ["Electronics", "Automobiles", "Robotics", "Finance"],
                "major_companies": ["Toyota", "Sony", "Honda"]
            }
        ],
        "economic_indicators": {
            "gdp": "Gross Domestic Product - total value of goods/services produced",
            "inflation": "Rate of price increase over time",
            "unemployment": "Percentage of people without jobs",
            "interest_rates": "Cost of borrowing money",
            "stock_markets": "Valuation of companies and economy health"
        },
        "industries": [
            {"name": "Technology", "growth_rate": "High", "disruption": "Very High"},
            {"name": "Finance", "growth_rate": "Stable", "disruption": "High"},
            {"name": "Healthcare", "growth_rate": "High", "disruption": "High"},
            {"name": "Energy", "growth_rate": "Medium", "disruption": "Very High"},
            {"name": "Transportation", "growth_rate": "High", "disruption": "Very High"}
        ]
    }
    
    # ============================================================
    # COMPANIES & BUSINESS KNOWLEDGE BASE
    # ============================================================
    
    MAJOR_COMPANIES = {
        "tech_giants": [
            {
                "name": "Apple Inc.",
                "founded": 1976,
                "headquarters": "Cupertino, California",
                "products": ["iPhone", "Mac", "iPad", "Apple Watch"],
                "market_cap": "3.0T+",
                "employees": 164000
            },
            {
                "name": "Microsoft",
                "founded": 1975,
                "headquarters": "Redmond, Washington",
                "products": ["Windows", "Office", "Azure", "Xbox"],
                "market_cap": "3.0T+",
                "employees": 221000
            },
            {
                "name": "Google (Alphabet)",
                "founded": 1998,
                "headquarters": "Mountain View, California",
                "products": ["Search", "Gmail", "YouTube", "Cloud"],
                "market_cap": "2.0T+",
                "employees": 190000
            }
        ],
        "sectors": {
            "Technology": ["Apple", "Microsoft", "Google", "Amazon", "Meta"],
            "Finance": ["JPMorgan", "Goldman Sachs", "Bank of America"],
            "Energy": ["Saudi Aramco", "ExxonMobil", "Shell"],
            "Manufacturing": ["Toyota", "Volkswagen", "General Motors"],
            "Retail": ["Walmart", "Amazon", "Alibaba"]
        }
    }
    
    # ============================================================
    # SCIENCE & TECHNOLOGY KNOWLEDGE BASE
    # ============================================================
    
    SCIENCE = {
        "major_fields": [
            {
                "field": "Quantum Computing",
                "description": "Computing based on quantum mechanics principles",
                "applications": ["Drug discovery", "Optimization", "Cryptography"],
                "leaders": ["IBM", "Google", "D-Wave"]
            },
            {
                "field": "Artificial Intelligence",
                "description": "Machines that simulate human intelligence",
                "applications": ["NLP", "Computer Vision", "Robotics", "Autonomous systems"],
                "breakthroughs": ["Deep Learning (2012)", "Transformers (2017)", "LLMs (2022)"]
            },
            {
                "field": "Biotechnology",
                "description": "Using biological systems for technology",
                "applications": ["Gene therapy", "CRISPR", "Vaccines", "Synthetic biology"],
                "impact": "Medical breakthroughs, personalized medicine"
            },
            {
                "field": "Renewable Energy",
                "description": "Sustainable energy sources",
                "types": ["Solar", "Wind", "Hydro", "Geothermal", "Hydrogen"],
                "impact": "Climate change mitigation, energy independence"
            }
        ]
    }
    
    # ============================================================
    # BIOLOGY & NATURE KNOWLEDGE BASE
    # ============================================================
    
    BIOLOGY = {
        "major_processes": [
            {
                "name": "Photosynthesis",
                "equation": "6CO₂ + 6H₂O + light energy → C₆H₁₂O₆ + 6O₂",
                "function": "Convert light energy to chemical energy",
                "organisms": "Plants, algae, some bacteria",
                "importance": "Produces oxygen, foundation of food chain"
            },
            {
                "name": "Cellular Respiration",
                "equation": "C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + Energy (ATP)",
                "function": "Convert glucose to energy",
                "organisms": "All living cells",
                "importance": "Powers cellular functions, releases energy"
            },
            {
                "name": "DNA Replication",
                "description": "Process of copying genetic information",
                "mechanism": "Semi-conservative replication by DNA polymerase",
                "importance": "Cell division, inheritance, evolution"
            }
        ],
        "ecosystems": [
            {
                "name": "Rainforests",
                "biodiversity": "Highest on Earth",
                "threats": ["Deforestation", "Climate change"],
                "species": "40% of all species live in rainforests"
            },
            {
                "name": "Coral Reefs",
                "biodiversity": "Marine hotspots",
                "threats": ["Warming oceans", "Ocean acidification", "Pollution"],
                "value": "Protect coastlines, support fisheries"
            },
            {
                "name": "Oceans",
                "coverage": "71% of Earth",
                "biodiversity": "Most species live underwater",
                "threats": ["Overfishing", "Pollution", "Climate change"]
            }
        ]
    }
    
    # ============================================================
    # GENERAL KNOWLEDGE DATABASE
    # ============================================================
    
    GENERAL_KNOWLEDGE = {
        "world_geography": {
            "continents": 7,
            "countries": 195,
            "largest_countries": ["Russia", "Canada", "United States", "China", "Brazil"],
            "largest_cities": ["Tokyo", "Delhi", "Shanghai", "São Paulo", "Mexico City"]
        },
        "human_achievements": [
            "First human in space (Yuri Gagarin, 1961)",
            "Moon landing (Apollo 11, 1969)",
            "Internet (1990s)",
            "Smartphone revolution (2007+)",
            "Gene editing (CRISPR, 2012+)"
        ],
        "timeline_milestones": [
            {"year": 1440, "event": "Printing press invented by Gutenberg"},
            {"year": 1859, "event": "Darwin publishes Origin of Species"},
            {"year": 1905, "event": "Einstein's theory of relativity"},
            {"year": 1945, "event": "First atomic bomb"},
            {"year": 1969, "event": "Moon landing"},
            {"year": 1989, "event": "World Wide Web invented"},
            {"year": 2001, "event": "Wikipedia launched"},
            {"year": 2016, "event": "AlphaGo defeats Lee Sedol"},
            {"year": 2022, "event": "ChatGPT releases"}
        ]
    }
    
    @classmethod
    def get_research_topics(cls) -> Dict[str, List[str]]:
        """Get all available research topics"""
        return {
            "society_and_culture": [
                "Civilizations",
                "World wonders",
                "Cultural movements",
                "Religious systems"
            ],
            "history": [
                "Great leaders",
                "Military commanders",
                "Historical wars",
                "Political movements"
            ],
            "economics": [
                "Major economies",
                "Economic indicators",
                "Industries",
                "Market analysis"
            ],
            "companies": [
                "Tech giants",
                "Fortune 500",
                "Industry leaders",
                "Startups"
            ],
            "science": [
                "Quantum computing",
                "Artificial intelligence",
                "Biotechnology",
                "Renewable energy",
                "Space exploration"
            ],
            "biology_and_nature": [
                "Photosynthesis",
                "DNA and genetics",
                "Ecosystems",
                "Species and biodiversity",
                "Conservation"
            ],
            "general_knowledge": [
                "World geography",
                "Human achievements",
                "Historical timelines",
                "Natural phenomena"
            ]
        }
    
    @classmethod
    def search_knowledge_base(cls, query: str) -> Dict[str, Any]:
        """Search knowledge base for relevant information"""
        query_lower = query.lower()
        
        # Search across all knowledge bases
        results = {
            "query": query,
            "found_topics": [],
            "knowledge_base": None
        }
        
        # Check civilizations
        if any(word in query_lower for word in ["civilization", "ancient", "egypt", "rome", "greece"]):
            results["knowledge_base"] = cls.SOCIETY_TOPICS
            results["found_topics"].append("Society & Culture")
        
        # Check leaders/fighters
        if any(word in query_lower for word in ["leader", "fighter", "commander", "general", "king"]):
            results["knowledge_base"] = cls.GREAT_LEADERS
            results["found_topics"].append("Great Leaders")
        
        # Check wars
        if any(word in query_lower for word in ["war", "battle", "conflict", "military"]):
            results["knowledge_base"] = cls.WARS
            results["found_topics"].append("Wars & Conflicts")
        
        # Check economics
        if any(word in query_lower for word in ["economy", "gdp", "finance", "market", "economics"]):
            results["knowledge_base"] = cls.ECONOMICS
            results["found_topics"].append("Economics")
        
        # Check companies
        if any(word in query_lower for word in ["company", "companies", "business", "corporation", "industry"]):
            results["knowledge_base"] = cls.MAJOR_COMPANIES
            results["found_topics"].append("Companies")
        
        # Check science
        if any(word in query_lower for word in ["science", "technology", "quantum", "ai", "energy"]):
            results["knowledge_base"] = cls.SCIENCE
            results["found_topics"].append("Science & Technology")
        
        # Check biology
        if any(word in query_lower for word in ["biology", "photosynthesis", "dna", "ecosystem", "nature"]):
            results["knowledge_base"] = cls.BIOLOGY
            results["found_topics"].append("Biology & Nature")
        
        # Check general knowledge
        if any(word in query_lower for word in ["general", "knowledge", "world", "geography", "timeline"]):
            results["knowledge_base"] = cls.GENERAL_KNOWLEDGE
            results["found_topics"].append("General Knowledge")
        
        return results


if __name__ == "__main__":
    # Test the knowledge base
    print("Available Research Topics:")
    topics = ResearchDataProvider.get_research_topics()
    for category, topic_list in topics.items():
        print(f"\n{category}:")
        for topic in topic_list:
            print(f"  - {topic}")
    
    print("\n" + "="*50)
    print("Testing knowledge base search:")
    
    test_queries = [
        "Tell me about ancient Egypt",
        "What were the major world wars?",
        "Which companies lead the tech industry?",
        "Explain photosynthesis and biology",
        "What is quantum computing?"
    ]
    
    for query in test_queries:
        result = ResearchDataProvider.search_knowledge_base(query)
        print(f"\nQuery: {query}")
        print(f"Found topics: {result['found_topics']}")
