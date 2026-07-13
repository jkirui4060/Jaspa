import argparse

from jaspa import __version__
from jaspa.core.controller import AppController
from jaspa.core.dispatcher import CapabilityDispatcher
from jaspa.capability.registry import CapabilityRegistry
from jaspa.providers.adapter import ProviderAdapter
from jaspa.portal.status import PortalStatus

from jaspa.agents.service import AgentService
from jaspa.agents.manager import AgentManager


def doctor():

    print("--- Jaspa Doctor Report ---")

    reg = CapabilityRegistry()
    ctrl = AppController()

    ctrl.initialize(registry=reg)

    print("Capability Registry: OK")

    adapter = ProviderAdapter()

    print(f"Providers Discovered: {len(adapter.available_providers())}")
    print("System Health: OK")


def run_shell():

    registry = CapabilityRegistry()

    controller = AppController()

    controller.initialize(registry=registry)

    dispatcher = CapabilityDispatcher(registry)

    print("Jaspa Shell")
    print("Type 'exit' to quit.\n")

    while True:

        prompt = input("jaspa> ").strip()

        if prompt.lower() in ("exit", "quit"):
            break

        if not prompt:
            continue

        capability = dispatcher.dispatch(prompt)

        result = capability.execute(prompt)

        print(f"\n[{capability.name}]\n")

        if isinstance(result, dict):

            if result.get("stdout"):
                print(result["stdout"], end="")

            elif result.get("data"):
                print(result["data"])

            elif result.get("message"):
                print(result["message"])

            else:
                print(result)

            if result.get("stderr"):
                print(result["stderr"], end="")

        else:
            print(result)

        print()


def main():

    parser = argparse.ArgumentParser(
        description="Jaspa AI Operating System"
    )

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("doctor")
    subparsers.add_parser("version")
    subparsers.add_parser("capabilities")
    subparsers.add_parser("providers")
    subparsers.add_parser("shell")
    subparsers.add_parser("portal")

    agent_parser = subparsers.add_parser("agent")
    agent_parser.add_argument(
        "action",
        choices=[
            "start",
            "stop",
            "status"
        ]
    )

    args = parser.parse_args()

    if args.command == "doctor":

        doctor()

    elif args.command == "version":

        print(f"Jaspa Version: {__version__}")

    elif args.command == "capabilities":

        reg = CapabilityRegistry()

        ctrl = AppController()

        ctrl.initialize(registry=reg)

        print(reg.list())

    elif args.command == "providers":

        adapter = ProviderAdapter()

        print(
            f"Providers: {adapter.available_providers()}, "
            f"Health: {adapter.health()}"
        )

    elif args.command == "shell":

        run_shell()

    elif args.command == "portal":

        reg = CapabilityRegistry()

        ctrl = AppController()

        ctrl.initialize(registry=reg)

        adapter = ProviderAdapter()

        manager = AgentManager(reg)

        portal = PortalStatus(
            controller=ctrl,
            registry=reg,
            adapter=adapter,
            manager=manager
        )

        portal.display()

    elif args.command == "agent":

        service = AgentService()

        if args.action == "start":

            service.start()

        elif args.action == "stop":

            service.stop()

        elif args.action == "status":

            print(service.status())

    else:

        parser.print_help()


if __name__ == "__main__":
    main()
