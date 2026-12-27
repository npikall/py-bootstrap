from example import greet


def test_that_testing_package_is_working():
    got = greet()
    want = "Hello from example"

    assert got == want
