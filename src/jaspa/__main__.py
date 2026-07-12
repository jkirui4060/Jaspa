import argparse

from jaspa.core.controller import AppController
from jaspa.capability.registry import CapabilityRegistry
from jaspa.providers.adapter import ProviderAdapter
from jaspa.portal.status import PortalStatus
from jaspa import __version__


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

    adapter = ProviderAdapter()

    print("Jaspa Shell")
    print("Type 'exit' to quit.\n")


    while True:

        prompt = input("jaspa> ")

        if prompt.lower() in ("exit", "quit"):
            break


        result = adapter.execute(prompt)


        if result["status"] == "success":

            capability = result.get("capability", "unknown")

            provider = result.get("provider", "unknown")

            print(f"\n[{capability} → {provider}]\n")

            print(result["data"])

            print()


        else:

            print(f"\nError: {result['message']}\n")



def main():

    parser = argparse.ArgumentParser(
        description="Jaspa AI-OS CLI"
    )


    subparsers = parser.add_subparsers(
        dest="command"
    )


    subparsers.add_parser("doctor")

    subparsers.add_parser("version")

    subparsers.add_parser("capabilities")

    subparsers.add_parser("providers")

    subparsers.add_parser("shell")

    subparsers.add_parser("portal")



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


        portal = PortalStatus(
            controller=ctrl,
            registry=reg,
            adapter=adapter
        )


        print(portal.snapshot())



    else:

        parser.print_help()



if __name__ == "__main__":

    main()
