from jaspa.capability.registry import CapabilityRegistry


class CapabilityDispatcher:

    def __init__(self, registry: CapabilityRegistry):
        self.registry = registry

    def dispatch(self, prompt: str):

        text = prompt.strip().lower()

        # Git commands
        if text.startswith("git"):
            return self.registry.get("git")

        # Terminal commands
        terminal_commands = (
            "ls",
            "pwd",
            "cd",
            "mkdir",
            "rm",
            "cp",
            "mv",
            "cat",
            "nano",
            "touch",
            "chmod",
            "find",
            "grep"
        )

        if text.startswith(terminal_commands):
            return self.registry.get("terminal")

        # Memory
        if text.startswith("remember"):
            return self.registry.get("memory")

        # Planning
        if text.startswith("plan"):
            return self.registry.get("planning")

        # Documents
        if text.startswith("document") or text.startswith("summarize"):
            return self.registry.get("document")

        # Web
        if text.startswith("search") or text.startswith("web"):
            return self.registry.get("web")

        # Default
        return self.registry.get("chat")
