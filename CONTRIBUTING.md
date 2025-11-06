# Contributing Guidelines

Thank you for your interest in contributing! We welcome contributions to this project.

## How to Contribute

### Creating an Issue

If you have identified an area for improvement, [open an issue](https://github.com/UNDP-Data/fastapi-starter-kit/issues)
to let us know. Before you start working on your code contribution, we recommend that you open an issue to discuss it
with the community too.

### Code Contributions

1. [Fork the repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)
2. [Create your branch](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository)
   from `main`.
3. [Create a virtual environment](https://docs.python.org/3/library/venv.html#creating-virtual-environments):
   ```bash
   python -m venv .venv
   ```
4. [Install the dependencies](https://pip.pypa.io/en/stable/cli/pip_install/#pip-install):
   ```bash
   pip install -r requirements-dev.txt
   # or
   make install
   ```
5. **Write tests** for new features or bug fixes. See examples under [tests](./tests) directory.
6. **Run all tests** locally to ensure nothing breaks:
   ```bash
   make test
   ```
7. **Commit your changes** with a clear, descriptive message,
   following [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).
8. **Push your branch**
   and [open a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
   against `main`.
9. Wait for a review and feedback for your changes to be accepted and merged.

### Pull Request Guidelines

- Make sure your properly describe your changes in the pull request template.
- Keep PRs focused and small.
- Ensure all tests pass and add new tests if needed.
- Update documentation if your changes affect usage.

### Code Style

- Follow [PEP 8](https://peps.python.org/pep-0008/) for Python code.
- Use clear, descriptive variable and function names.
- Format your code with `black` and `isort` before committing.
   ```bash
   make format
   ```

---

**Need help?** Do not hesitate to [open an issue](https://github.com/UNDP-Data/fastapi-starter-kit/issues)!

---
