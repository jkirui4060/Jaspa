import subprocess

from jaspa.capability.base import Capability


class GitCapability(Capability):

    @property
    def name(self):
        return "git"

    def execute(self, command: str):

        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )

        return {
            "status": "success" if result.returncode == 0 else "error",
            "capability": "git",
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }

    def health_check(self):
        return True
