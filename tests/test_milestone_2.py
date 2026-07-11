import asyncio
from jaspa.core.controller import AppController
from jaspa.core.state import LifecycleState

async def test_milestone_2():
    controller = AppController()
    
    # Initialize with mock subsystems
    controller.initialize(
        config={}, 
        dispatcher={}, 
        memory={}, 
        registry={}
    )
    
    assert controller.state() == "READY"
    
    controller.start()
    assert controller.state() == "OPERATIONAL"
    
    health = controller.health()
    assert health["state"] == "OPERATIONAL"
    assert all(health["subsystems"].values())
    
    controller.stop()
    assert controller.state() == "TERMINATED"
    print("Milestone 2 Verification Passed")

if __name__ == "__main__":
    asyncio.run(test_milestone_2())
