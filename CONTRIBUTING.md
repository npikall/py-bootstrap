# Contributing

Contributions are welcome, and they are greatly appreciated! Every little bit helps, and credit will always be given.

You can contribute in many ways:

## Types of Contributions

### Report Bugs

Report bugs at [`github.com/npikall/py-bootstrap`][repo].

If you are reporting a bug, please include:

- Your operating system name and version.
- Any details about your local setup that might be helpful in troubleshooting.
- Detailed steps to reproduce the bug.

### Fix Bugs

Look through the GitHub issues for bugs. Anything tagged with "bug" and "help wanted" is open to whoever wants to implement it.

### Implement Features

Look through the GitHub issues for features. Anything tagged with "enhancement" and "help wanted" is open to whoever wants to implement it.

### Write Documentation

`py-bootstrap` could always use more documentation, whether as part of the official docs, in docstrings, or even on the web in blog posts, articles, and such.

### Submit Feedback

The best way to send feedback is to file an issue at [`github.com/npikall/py-bootstrap`][repo].

If you are proposing a feature:

- Explain in detail how it would work.
- Keep the scope as narrow as possible, to make it easier to implement.
- Remember that this is a volunteer-driven project, and that contributions are welcome :)

## Get Started!

Ready to contribute? Here's how to set up `py-bootstrap` for local development.

1. Fork the `py-bootstrap` repo on GitHub.
2. Clone your fork locally:
   ```sh
   git clone git@github.com:npikall/py-bootstrap.git
   ```

3. Install the dependencies. This project only needs `uv`, install it like so:
   ```sh
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

4. Install Tools. All tools can be installed via PyPI, the most important is the taskrunner `just`.
   ```sh
   uv tool install rust-just
   ```

5. Create a virtualenv. Assuming you have [uv] and [Just] installed, this is how you set up your fork for local development:
   ```sh
   # to setup the virtual environment (or use just venv)
   uv sync

   # to install the pre-commit hooks
   uvx prek install
   ```

6. Create a branch for local development:
   ```sh
   git checkout -b name-of-your-bugfix-or-feature
   ```
   Now you can make your changes locally.

7. When you're done making changes, format and check your changes, and run the tests.
   ```sh
   just fmt
   just lint
   just test
   ```
   The tests compare the rendered template with approved files in `tests/testdata/`.
   If you changed the template on purpose, review the differences and approve them.
   This needs [delta] and [gum].
   ```sh
   just review
   ```

8. Commit your changes and push your branch to GitHub:
   ```sh
   git add .
   git commit -m "Your detailed description of your changes."
   git push origin name-of-your-bugfix-or-feature
   ```

9. Submit a pull request through the GitHub website.

## Pull Request Guidelines

Before you submit a pull request, check that it meets these guidelines:

1. The pull request should include tests.
2. If the pull request adds functionality, the docs should be updated. Put your new functionality into a function with a docstring, and add the feature to the list in README.md.
3. The pull request should work for Python 3.13 and later. Tests run in GitHub Actions on every push, make sure that they pass.

## Deploying

A reminder for the maintainers on how to deploy. Make sure all your changes are committed. `just release` lints, tests and checks that the dependencies are up to date. If the dependency check fails, run `just update` first. Then run:

```sh
just release patch # target can be semver or bump incrementation
git push
git push --tags
```

You can set up a [GitHub Actions workflow](https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python#publishing-to-pypi) to automatically deploy your package to PyPI when you push a new tag.

[uv]: https://docs.astral.sh/uv/
[delta]: https://github.com/dandavison/delta
[gum]: https://github.com/charmbracelet/gum
[Just]: https://github.com/casey/just
[repo]: https://github.com/npikall/py-bootstrap/issues
