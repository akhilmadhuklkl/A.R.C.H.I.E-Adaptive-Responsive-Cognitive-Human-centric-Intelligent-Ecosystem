"""Single-owner identity model for the local-only v0.1 API."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LocalOwnerPrincipal:
    """Internal identity for the sole local owner, without account data."""

    subject: str = "local-owner"
    identity_source: str = "local_process"


_LOCAL_OWNER = LocalOwnerPrincipal()


def get_local_owner_principal() -> LocalOwnerPrincipal:
    """Return the process-local owner identity for an authorized session."""
    return _LOCAL_OWNER
