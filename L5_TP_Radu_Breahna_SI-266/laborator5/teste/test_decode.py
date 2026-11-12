import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from arsenal.forensics.decode import desfa


def test_base64():
    strat, b = desfa("U2FsdXQ=")
    assert strat == "base64"
    assert b == b"Salut"
    print("test_base64 TRECUT")


def test_hex():
    strat, b = desfa("48656c6c6f")
    assert strat == "hex"
    assert b == b"Hello"
    print("test_hex TRECUT")


def test_url():
    strat, b = desfa("%2Fetc%2Fpasswd")
    assert strat == "url"
    print("test_url TRECUT")


if __name__ == "__main__":
    test_base64()
    test_hex()
    test_url()
    print("Toate testele au trecut!")
