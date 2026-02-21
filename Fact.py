from typing import Any

class Fact:
    def __init__(self, name: str, value:Any, confidence:float=1.0):
        self.name = name
        self.value = value
        self.confidence = confidence

    def __repr__(self):
        return f'{self.name} = {self.value} (уверенность: {self.confidence})'

class SymptomFact(Fact):
    def __init__(self, symptom:str,present:bool):
        super().__init__(f"symptom_{symptom}",present)
        self.symptom = symptom

    def __repr__(self):
        status = "есть" if self.value else "нет"
        return f"Симптом '{self.symptom}': {status}"

class HypothesisFact(Fact):
    def __init__(self, component:str,state:str,confidence:float):
        super().__init__(f"hyp_{component}",state,confidence)
        self.component = component
        self.state = state

    def __repr__(self):
        return f"Гипотеза: {self.component} = {self.state} (уверенность: {self.confidence * 100}%)"

class DiagnosisFact(Fact):
    def __init__(self, problem:str,recommendation:str,confidence:float):
        super().__init__("Diagnosis",problem,confidence)
        self.problem = problem
        self.recommendation = recommendation

    def __repr__(self):
        return f"ДИАГНОЗ: {self.problem}\nРЕКОМЕНДАЦИЯ: {self.recommendation}\nУВЕРЕННОСТЬ: {self.confidence * 100}%"