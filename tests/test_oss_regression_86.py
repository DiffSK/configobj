from configobj import ConfigObj
from configobj.validate import Validator


def test_copy_defaults_preserves_encoding_when_configspec_has_none():
    config = ConfigObj(
        configspec=["name = string(default=caf\u00e9)"],
        encoding="utf8",
    )

    assert config.validate(Validator(), copy=True) is True
    assert config.encoding == "utf8"
    assert config.write() == ["name = caf\u00e9".encode("utf8")]
