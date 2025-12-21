import uuid
import json
from datetime import datetime
from typing import List, Dict, Any
from pydantic import BaseModel


class AgentExecution(BaseModel):
    agent_name: str
    task_name: str
    start_time: str
    end_time: str
    duration_seconds: float
    output_summary: str


class ExecutionTrace(BaseModel):
    run_id: str
    start_time: str
    end_time: str
    total_duration_seconds: float
    job_name: str
    agent_executions: List[AgentExecution]
    metadata: Dict[str, Any]


class ExecutionTracer:
    def __init__(self, job_name: str):
        self.run_id = str(uuid.uuid4())
        self.job_name = job_name
        self.start_time = datetime.now()
        self.agent_executions: List[AgentExecution] = []
        self.metadata: Dict[str, Any] = {}

    def log_agent_start(self, agent_name: str, task_name: str):
        """Log the start of an agent's task execution."""
        return {
            "agent_name": agent_name,
            "task_name": task_name,
            "start_time": datetime.now()
        }

    def log_agent_end(self, log_entry: dict, output_summary: str):
        """Log the completion of an agent's task execution."""
        end_time = datetime.now()
        duration = (end_time - log_entry["start_time"]).total_seconds()

        execution = AgentExecution(
            agent_name=log_entry["agent_name"],
            task_name=log_entry["task_name"],
            start_time=log_entry["start_time"].isoformat(),
            end_time=end_time.isoformat(),
            duration_seconds=round(duration, 3),
            output_summary=output_summary
        )

        self.agent_executions.append(execution)

    def finalize(self) -> ExecutionTrace:
        """Generate final execution trace."""
        end_time = datetime.now()
        total_duration = (end_time - self.start_time).total_seconds()

        return ExecutionTrace(
            run_id=self.run_id,
            start_time=self.start_time.isoformat(),
            end_time=end_time.isoformat(),
            total_duration_seconds=round(total_duration, 3),
            job_name=self.job_name,
            agent_executions=self.agent_executions,
            metadata=self.metadata
        )

    def save_trace(self, output_dir: str):
        """Save execution trace to JSON file."""
        import os
        trace = self.finalize()
        trace_path = os.path.join(output_dir, f"execution_trace_{self.run_id}.json")

        with open(trace_path, "w", encoding="utf-8") as f:
            json.dump(trace.dict(), f, indent=2)

        return trace_path