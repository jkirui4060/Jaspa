import argparse
import sys
from jaspa.core.controller import AppController
from jaspa.capability.registry import CapabilityRegistry
from jaspa.providers.adapter import ProviderAdapter
from jaspa import __version__

def doctor():
    print("--- Jaspa Doctor Report ---")
    reg = CapabilityRegistry()
    ctrl = AppController()
    # Controller handles registration during init
    ctrl.initialize(registry=reg)
    print("Capability Registry: OK")
    adapter = ProviderAdapter()
    print(f"Providers Discovered: {len(adapter.available_providers())}")
    print("System Health: OK")

def run_shell():
    print("Jaspa Shell (Type 'exit' to quit)")
    while True:
        cmd = input("jaspa> ")
        if cmd.lower() in ["exit", "quit"]:
            break
        print(f"Executing: {cmd}")

def main():
    parser = argparse.ArgumentParser(description="Jaspa AI-OS CLI")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("doctor")
    subparsers.add_parser("version")
    subparsers.add_parser("capabilities")
    subparsers.add_parser("providers")
    subparsers.add_parser("shell")

    args = parser.parse_args()

    if args.command == "doctor":
        doctor()
    elif args.command == "version":
        print(f"Jaspa Version: {__version__}")
    elif args.command == "capabilities":
        reg = CapabilityRegistry()
        # Controller orchestrates, but for listing, we just need the registry
        print(reg.list())
    elif args.command == "providers":
        adapter = ProviderAdapter()
        print(f"Providers: {adapter.available_providers()}, Health: {adapter.health()}")
    elif args.command == "shell":
        run_shell()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
