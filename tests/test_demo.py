from foliopulse.demo import demo_mode_enabled


def test_demo_mode_needs_both_variables():
    assert not demo_mode_enabled({})
    assert not demo_mode_enabled({"FOLIOPULSE_DEMO": "1"})
    assert not demo_mode_enabled({"FIRESTORE_EMULATOR_HOST": "127.0.0.1:8080"})
    assert not demo_mode_enabled({"FOLIOPULSE_DEMO": "true", "FIRESTORE_EMULATOR_HOST": "127.0.0.1:8080"})
    assert demo_mode_enabled({"FOLIOPULSE_DEMO": "1", "FIRESTORE_EMULATOR_HOST": "127.0.0.1:8080"})
