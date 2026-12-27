from my_custom_module import greet


def test_that_testing_package_is_working():
    got = greet()
    want = "Hello from my-custom-package"

    assert got == want
