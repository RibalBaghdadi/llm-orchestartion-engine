# pipeline.py
from typing import Dict, Any

from llm.llm import generate_response
from memory.memory import Memory
from guardrails.guardrails import input_guardrails, output_guardrails
from retrieval.retriever import Retriever
from cache.semantic_cache import SemanticCache
from router.router import Router
from reranker.reranker import Reranker
from tools.tools import tool_selector

class OrchestrationPipeline:
    """Orchestrates the modular LLM components through a 10-step flow using a shared state."""
    
    def __init__(self):
        self.memory = Memory()
        self.cache = SemanticCache()
        self.router = Router()
        self.retriever = Retriever()
        self.reranker = Reranker()
        
    def _log(self, step: str, state: Dict[str, Any], keys: list = None):
        print(f"\n[Step] {step}")
        if keys:
            for k in keys:
                if k in state:
                    val = state[k]
                    # Format lists or dict for brevity
                    if isinstance(val, list) and val:
                         print(f"  > {k}: {val[0]} (... {len(val)-1} more items)")
                    else:
                         print(f"  > {k}: {val}")

        
    def _input_guardrails(self, state: Dict[str, Any]):
        is_safe, response = input_guardrails(state["query"])
        state["input_safe"] = is_safe
        if not is_safe:
             state["llm_response"] = response
        
    def _semantic_cache_check(self, state: Dict[str, Any]):
        state["cached_response"] = self.cache.get(state["query"])
        
    def _router_decision(self, state: Dict[str, Any]):
        state["route"] = self.router.route(state["query"])
        
    def _memory_retrieval(self, state: Dict[str, Any]):
        # Uses string summary for simplicity
        state["history"] = self.memory.retrieve_memory(state["query"])
        
    def _retrieval(self, state: Dict[str, Any]):
        state["retrieved_docs"] = self.retriever.retrieve(state["query"])
        
    def _reranking(self, state: Dict[str, Any]):
        state["reranked_docs"] = self.reranker.rerank(state["query"], state["retrieved_docs"])
        
    def _tool_usage(self, state: Dict[str, Any]):
        state["tool_output"] = tool_selector(state.get("route", ""), state["query"])
        state["selected_tool"] = "calculator" if state.get("route") == "tool" else None
        
    def _llm_generation(self, state: Dict[str, Any]):
        context_parts = []
        if state.get("history"):
             context_parts.append(f"Past History:\n{state['history']}")
        if state.get("reranked_docs"):
             context_parts.append(f"Retrieved Documents:\n" + "\n".join(state["reranked_docs"]))
             
        context = "\n\n".join(context_parts)
        model_type = "small_model" if state.get("route") == "small_model" else "large_model"
        state["llm_response"] = generate_response(state["query"], context, model_type)
        
    def _output_guardrails(self, state: Dict[str, Any]):
        is_safe, response = output_guardrails(state.get("llm_response", ""))
        state["output_safe"] = is_safe
        if not is_safe:
             state["llm_response"] = response
        
    def _cache_save(self, state: Dict[str, Any]):
        if state.get("output_safe", False):
            self.cache.set(state["query"], state["llm_response"])

    def run(self, query: str, debug: bool = True) -> Dict[str, Any]:
          """Execute the full 10-step pipeline orchestrating modules."""
          # Initialize state
          state = {"query": query}
          if debug: print("\n=== Pipeline Execution Start ===")
          
          # 1. Input Guardrails
          self._input_guardrails(state)
          if debug: self._log("Input Guardrails", state, ["input_safe"])
          if not state.get("input_safe", False):
              if debug: print("\n=== Execution Aborted ===")
              return state
              
          # 2. Semantic Cache Check
          self._semantic_cache_check(state)
          if debug: self._log("Semantic Cache Check", state, ["cached_response"])
          if state.get("cached_response"):
              state["llm_response"] = state["cached_response"]
              if debug: print("\n=== Execution Finished from Cache ===")
              return state
              
          # 3. Router Decision
          self._router_decision(state)
          if debug: self._log("Router Decision", state, ["route"])
          
          # 4. Memory Retrieval
          self._memory_retrieval(state)
          if debug: self._log("Memory Retrieval", state, ["history"])
          
          # 5. Retrieval
          self._retrieval(state)
          if debug: self._log("Retrieval", state, ["retrieved_docs"])
          
          # 6. Reranking
          self._reranking(state)
          if debug: self._log("Reranking", state, ["reranked_docs"])
          
          # 7. Tool Usage (Optional)
          self._tool_usage(state)
          if debug: self._log("Tool Usage", state, ["selected_tool"])
          
          # 8. LLM Generation
          self._llm_generation(state)
          if debug: self._log("LLM Generation", state, ["llm_response"])
          
          # 9. Output Guardrails
          self._output_guardrails(state)
          if debug: self._log("Output Guardrails", state, ["output_safe"])
          
          # 10. Cache Save
          self._cache_save(state)
          if debug: self._log("Cache Save", state)
          
          # Save message history for simplicity in orchestrator
          self.memory.add_query(query)
          
          if debug: print("\n=== Pipeline Execution Finished ===")
          return state


def get_pipeline():
    return OrchestrationPipeline()
