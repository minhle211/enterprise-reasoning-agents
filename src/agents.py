import json
from openai import AzureOpenAI
from src.config import Config, get_project_client
from src.tools import EnterpriseIQTools

class EnterpriseLearningOrchestrator:
    def __init__(self):
        # Establish connection client
        self.client = get_project_client()
        # Initialize an inference client through Azure OpenAI deployment 
        self.ai_client = self.client.inference.get_azure_openai_client(
            api_version="2024-06-01"
        )
        self.model = Config.MODEL_DEPLOYMENT

    def _call_agent_layer(self, system_prompt: str, user_input: str) -> str:
        """Helper to uniform processing loops across our execution tree."""
        response = self.ai_client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            temperature=0.2 # Low temperature to enforce strict reasoning patterns
        )
        return response.choices[0].message.content

    def execute_workflow(self, employee_id: str, certification_goal: str) -> Dict[str, Any]:
        print(f"\n🚀 Initializing Multi-Agent Optimization Loop for Employee: {employee_id}...")

        # -------------------------------------------------------------
        # STEP 1: Ground System context via IQ Layers
        # -------------------------------------------------------------
        work_context = EnterpriseIQTools.query_work_iq(employee_id)
        semantic_rules = EnterpriseIQTools.query_fabric_iq()
        knowledge_base = EnterpriseIQTools.query_foundry_iq(certification_goal)

        # -------------------------------------------------------------
        # AGENT 1: Learning Path Curator Agent
        # -------------------------------------------------------------
        curator_prompt = (
            "You are an expert Learning Path Curator Agent. Your role is to map certification goals "
            "to specific skill tracks using verified documentation. You MUST ground your suggestions "
            f"directly in this content block: {knowledge_base}. Return clear tracks with citations."
        )
        curated_output = self._call_agent_layer(curator_prompt, f"Map path for: {certification_goal}")
        print("✅ [Curator Agent] Synthesized grounded learning path targets.")

        # -------------------------------------------------------------
        # AGENT 2: Study Plan Generator Agent
        # -------------------------------------------------------------
        planner_prompt = (
            "You are a Study Plan Generator Agent. Your role is to build actionable milestones. "
            f"You must align plans with corporate operational guidelines: {semantic_rules}. "
            f"Take into account the learner's specific profile limitations: {work_context}."
        )
        planner_input = f"Curated Path: {curated_output}. Devise weekly structure."
        plan_output = self._call_agent_layer(planner_prompt, planner_input)
        print("✅ [Study Plan Agent] Optimized capacity-aware milestone schedule.")

        # -------------------------------------------------------------
        # AGENT 3: Engagement Agent
        # -------------------------------------------------------------
        engagement_prompt = (
            "You are an AI Engagement Agent tracking individual workforce progress. Your goal is to "
            "recommend contextual study focus reminders. Tailor timing patterns to avoid overloading "
            f"meetings. Base your logic entirely on these calendar signals: {work_context}."
        )
        engagement_output = self._call_agent_layer(engagement_prompt, f"Current plan highlights: {plan_output}")
        print("✅ [Engagement Agent] Generated targeted team nudges and focus slots.")

        # -------------------------------------------------------------
        # AGENT 4: Assessment Agent
        # -------------------------------------------------------------
        assessment_prompt = (
            "You are an Assessment Agent. Generate 2 targeted, highly relevant practice evaluation questions "
            f"grounded in internal technical documentation: {knowledge_base}. Provide answers with accurate source citations."
        )
        assessment_output = self._call_agent_layer(assessment_prompt, f"Assess readiness for: {certification_goal}")
        print("✅ [Assessment Agent] Constructed grounded, cited evaluation dataset.")

        # -------------------------------------------------------------
        # AGENT 5: Manager Insights Agent
        # -------------------------------------------------------------
        manager_prompt = (
            "You are a Manager Insights Agent. Aggregate organizational data to surface executive readiness metrics "
            "and potential risk points. CRITICAL: Redact all direct private identifiers (PII/emails) and use clean "
            f"synthetic metrics. Structural Rules: {semantic_rules}. Worker baseline profiles: {work_context}."
        )
        manager_input = f"Path Data: {curated_output}, Schedule Data: {plan_output}."
        manager_output = self._call_agent_layer(manager_prompt, manager_input)
        print("✅ [Manager Insights Agent] Rendered risk vectors and team metrics summary.")

        # Assemble unified payload for frontend consumption or pipeline evaluation
        return {
            "employee_id": employee_id,
            "certification": certification_goal,
            "curated_path": curated_output,
            "study_plan": plan_output,
            "engagement_strategy": engagement_output,
            "sample_assessment": assessment_output,
            "manager_dashboard_insights": manager_output
        }

if __name__ == "__main__":
    # Test execution harness simulating a live workflow run
    orchestrator = EnterpriseLearningOrchestrator()
    
    # Run simulation for Cloud Engineer (EMP-001) targeting Azure Developer certs
    result = orchestrator.execute_workflow(employee_id="EMP-001", certification_goal="AZ-204")
    
    print("\n" + "="*60)
    print("🔥 AGENT EXECUTION SUMMARY RUN COMPLETE")
    print("="*60)
    print(f"\n[STUDY PLAN OUTLINE]\n{result['study_plan']}\n")
    print(f"\n[GROUNDED PRACTICE ASSESSMENT]\n{result['sample_assessment']}\n")
    print(f"\n[EXECUTIVE RISK AND INSIGHTS]\n{result['manager_dashboard_insights']}\n")