from Fact import Fact
class Engine:
    def __init__(self):
        self.facts={}
        self.rules=[]
        self.fired_rules=[]
        self.working_memory=[]

    def add_fact(self, fact: Fact):
        self.facts[fact.name] = fact
        self.working_memory.append(fact)

    def rule(self, condition, name=None, description=""):
        def decorator(func):
            rule_name=name or func.__name__
            self.rules.append({
                'name': rule_name,
                'condition': condition,
                'description': description or func.__doc__ or "",
                'function': func,
                'fired': False
            })
            return func
        return decorator

    def run(self):
        new_fact_added = True
        while new_fact_added:
            new_fact_added = False
            for rule in self.rules:
                if rule['fired']:
                    continue
                conditions_met = True
                for condition in rule['condition']:
                    if condition not in self.facts:
                        conditions_met = False
                        break
                    if hasattr(self.facts[condition], 'value') and self.facts[condition].value is False:
                        conditions_met = False
                        break
                if conditions_met:
                    new_fact=rule['function'](self.facts)
                    if new_fact and new_fact.name not in self.facts:
                        self.add_fact(new_fact)
                        rule['fired'] = True
                        self.fired_rules.append(rule)
                        new_fact_added = True
