from foliopulse.config import DISCLAIMER


def test_disclaimer_covers_advice_registration_estimates_and_brokers():
    text = DISCLAIMER.lower()
    for phrase in ("educational purposes only", "not investment", "sebi", "estimates", "not affiliated"):
        assert phrase in text
