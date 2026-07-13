from jaspa.agents.manager import AgentManager


class PortalStatus:

    def __init__(self, controller=None, registry=None, adapter=None):

        self.controller = controller
        self.registry = registry
        self.adapter = adapter

        self.agent_manager = AgentManager()

    def snapshot(self):

        return {
            "system": {
                "state": self.controller.state()
                if self.controller else "UNKNOWN"
            },

            "agents": [
                {
                    "name": agent.name,
                    "hostname": agent.hostname,
                    "os": agent.os,
                    "version": agent.version,
                    "health": agent.health()
                }
                for agent in self.agent_manager.agents()
            ],

            "capabilities": self.registry.list()
            if self.registry else [],

            "providers": {
                "available": self.adapter.available_providers()
                if self.adapter else []
            }
        }

    def display(self):

        data = self.snapshot()

        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print("      JASPA ENGINEERING PORTAL")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print()

        print("SYSTEM")
        print(f"  State      : {data['system']['state']}")
        print()

        print("CONNECTED AGENTS")

        for agent in data["agents"]:

            print(f"  🟢 {agent['hostname']}")
            print(f"     Name    : {agent['name']}")
            print(f"     OS      : {agent['os']}")
            print(f"     Version : {agent['version']}")
            print(f"     Health  : {agent['health']}")
            print()

        print("CAPABILITIES")

        for capability in data["capabilities"]:

            print(f"  ✓ {capability['name']}")

        print()

        print("PROVIDERS")

        for provider in data["providers"]["available"]:

            print(f"  ✓ {provider}")

        print()

        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
