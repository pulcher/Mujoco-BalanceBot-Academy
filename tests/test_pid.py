from src.controllers.pid import PID
p=PID(1,0,0)
assert p.update(1,0.1)>0
