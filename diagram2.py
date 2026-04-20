from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with Diagram("Web Service Architecture Showing Load Balancer with Controllers", show=False, direction="TB"):
    ELB("Load Balancer") >> [EC2("Controller Dept1"),
                            EC2("Controller Dept2"),
                            EC2("Controller Dept3"),
                            EC2("Controller Dept4"),
                            EC2("Controller Dept5"),
                            EC2("Controller Dept6")] >> RDS("Database")
    