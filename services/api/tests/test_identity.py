"""Tests for the local-only owner identity model."""

from archie_api.identity import LocalOwnerPrincipal, get_local_owner_principal


def test_local_owner_identity_is_stable_and_contains_no_account_data() -> None:
    owner = get_local_owner_principal()

    assert owner == LocalOwnerPrincipal()
    assert owner.subject == "local-owner"
    assert owner.identity_source == "local_process"


def test_local_owner_principal_is_immutable() -> None:
    owner = get_local_owner_principal()

    try:
        owner.subject = "another-user"  # type: ignore[misc]
    except AttributeError:
        pass
    else:
        raise AssertionError("local owner identity must be immutable")
