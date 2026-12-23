from dataclasses import dataclass, field

@dataclass(order=True)
class Job:
    name: str = field(compare=False)
    command: list[str] = field(compare=False)
    delay: int
    priority: int
    sequence: int 
    status: str = field(compare=False)
    
    def __init__(self, name, command, delay, priority, sequence, status):
        self.name = name
        self.command = command
        self.delay = delay
        self.priority = priority
        self.sequence = sequence
        self.status = status


    

    