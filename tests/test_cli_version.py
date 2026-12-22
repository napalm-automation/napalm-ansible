import pytest

import napalm_ansible


@pytest.mark.parametrize(
    "version, enabled", [("2.2.3.0", False), ("2.3.0.0", True), ("2.10.0", True)]
)
def test_action_plugins_version(monkeypatch, capsys, version, enabled):
    monkeypatch.setattr(napalm_ansible.ansible, "__version__", version)
    napalm_ansible.main()
    assert ("action_plugins =" in capsys.readouterr().out) is enabled
