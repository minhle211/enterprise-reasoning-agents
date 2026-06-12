import json
import os
from typing import Dict, Any, List

class EnterpriseIQTools:
    """
    Exposes functional hooks mimicking Microsoft IQ Intelligence Layers.
    Grounds multi-agent decisions in organizational boundaries, rules, and schedules.
    """
    
    @staticmethod
    def query_work_iq(employee_id: str) -> str:
        """
        Work IQ Layer: Fetches operational work patterns and calendar capacity context.
        Helps agents adjust study paces around meeting blocks and focus windows.
        """
        path = os.getenv("MOCK_WORK_IQ_PATH", "data/work_signals.json")
        try:
            if not os.path.exists(path):
                return "Work IQ Error: Connection offline. Synthetic data file missing."
                
            with open(path, "r") as f:
                records = json.load(f)
            
            for record in records:
                if record.get("employee_id") == employee_id:
                    return json.dumps(record, indent=2)
                    
            return f"Work IQ Notice: No operational profile located for Employee ID: {employee_id}"
        except Exception as e:
            return f"Error connecting to Work IQ endpoint: {str(e)}"

    @staticmethod
    def query_fabric_iq() -> str:
        """
        Fabric IQ Layer: Exposes organizational ontology metrics, core skills, 
        and compliance thresholds mapped to technical roles.
        """
        path = os.getenv("MOCK_FABRIC_IQ_PATH", "data/semantic_seed.json")
        try:
            if not os.path.exists(path):
                return "Fabric IQ Error: Semantic layer unreachable."
                
            with open(path, "r") as f:
                data = json.load(f)
                return json.dumps(data, indent=2)
        except Exception as e:
            return f"Error querying Fabric IQ semantic data: {str(e)}"

    @staticmethod
    def query_foundry_iq(query_term: str) -> str:
        """
        Foundry IQ Layer: Simulates targeted chunk retrieval from uploaded manuals.
        In production, this routes directly to an active Azure AI Search index.
        """
        doc_path = "data/internal_docs/engineering_guide.md"
        if not os.path.exists(doc_path):
            return "Foundry IQ Error: Grounding knowledge repository unavailable."
            
        with open(doc_path, "r") as f:
            content = f.read()
        
        # Emulate a semantic vector search chunk return based on input keywords
        query_lower = query_term.lower()
        if "204" in query_lower or "cloud" in query_lower:
            return (
                "[Source: data/internal_docs/engineering_guide.md]\n"
                "Role Mapping: Cloud Engineer -> Primary Target: AZ-204 (Developing Solutions). "
                "Secondary: AZ-305. Prerequisite: API architecture & data services. "
                "Guideline: 1-2 hours daily study. Benchmark: 75% score required before booking."
            )
        elif "400" in query_lower or "devops" in query_lower:
            return (
                "[Source: data/internal_docs/engineering_guide.md]\n"
                "Role Mapping: DevOps Engineer -> Primary Target: AZ-400 (Designing & Implementing Solutions). "
                "Prerequisite: Git workflows & automated deployment pipelines. "
                "Guideline: 1-2 hours daily study. Benchmark: 75% score required before booking."
            )
        
        # Fallback to returning general platform guidelines if no explicit keyword hits
        return (
            "[Source: data/internal_docs/engineering_guide.md]\n"
            "Operational Benchmarks: 1-2 hours daily focused study. "
            "Test Readiness Threshold: Target a minimum score of 75% on mock practice exams."
        )

# Self-contained unit test to verify tool operations locally
if __name__ == "__main__":
    print("--- Testing Tool Layer Integrations ---")
    
    # 1. Test Work IQ Fetch
    print("\n[Testing Work IQ Lookups...]")
    print(EnterpriseIQTools.query_work_iq("EMP-001"))
    
    # 2. Test Fabric IQ Fetch
    print("\n[Testing Fabric IQ Ontologies...]")
    print(EnterpriseIQTools.query_fabric_iq())
    
    # 3. Test Foundry IQ Target Semantic Chunk Search
    print("\n[Testing Foundry IQ Vector Chunk Matching...]")
    print(EnterpriseIQTools.query_foundry_iq("I need help with Cloud Engineer tracks"))