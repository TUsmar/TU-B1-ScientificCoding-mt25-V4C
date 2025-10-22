#from dataclasses import dataclass
import numpy as np
#from .dynamic import Submarine
class controller:
    def __init__(self, action: float):
        self.action = action
        

    def PDcontrol(positions,mission,t):
        # Simple proportional,differential controller to follow the reference depth
        # Gains
        Kp = 0.12
        Kd= 0.67

        lastObservation=0
        Verror=0
        
        # P component
        #observation=Submarine.get_position(t)
        observation=positions[t][1]
        error = mission.reference[t] - observation
        
        # D component
        if t>0: # since can't get data for x=-1 need to introduce derivative term after first step
            lastObservation=positions[t-1][1]
            Verror= (mission.reference[t]-mission.reference[t-1]) - (observation-lastObservation)

        # Control action
        action = Kp * error + Kd * Verror
        return (action)
