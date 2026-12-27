from my_awesome_project import greet


def test_that_testing_package_is_working():
    got = greet()
    want = "Hello from my-awesome-project"

    assert got == want
