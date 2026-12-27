# Contributing to Novux

Thank you for your interest in contributing to Novux!

Novux is a desktop environment project built with Python, PySide6, and Java. Contributions, improvements, bug reports, and suggestions are welcome.

## 1. Getting Started

Before contributing, make sure you have the following installed:

- Python
- Git
- Visual Studio Code (recommended)
- Java Development Kit (JDK) for Java engine development
- Apache Maven for Java engine development

## 2. Clone the Repository

Clone the repository:

```bash
git clone https://github.com/Claxer/Novux.git
```

Navigate into the project directory:

```bash
cd Novux
```

## 3. Set Up the Python Environment

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
pip install -r requirements.txt
```

## 4. Run Novux

Make sure the virtual environment is activated, then run:

```powershell
python main.py
```

## 5. Development Workflow

Novux uses Git branches to organize development.

The main branches are:

- `main` — Stable project version.
- `development` — General development and testing.
- Feature branches — Individual features, improvements, and bug fixes.

Before starting new work, update your local development branch:

```bash
git switch development
git pull origin development
```

Create a feature branch for your changes:

```bash
git switch -c feature/your-feature-name
```

## 6. Commit Your Changes

Use clear and descriptive commit messages.

Example:

```bash
git add .
git commit -m "Add new system monitoring feature"
```

Push your feature branch:

```bash
git push -u origin feature/your-feature-name
```

## 7. Pull Requests

When your changes are ready:

1. Open the Novux repository on GitHub.
2. Create a Pull Request.
3. Select your target branch.
4. Provide a clear description of your changes.
5. Explain any important updates or fixes.
6. Submit the Pull Request for review.

Feature branches should generally be merged into `development` first. Tested and approved changes can then be merged into `main`.

## 8. Contribution Guidelines

When contributing to Novux:

- Preserve existing functionality.
- Keep code organized and readable.
- Use descriptive names for files, classes, and functions.
- Avoid committing virtual environments and generated files.
- Test your changes before submitting a Pull Request.
- Update documentation when adding or modifying features.
- Keep commits focused on specific changes.

## 9. Reporting Issues

If you encounter bugs or problems, open an issue in the GitHub repository.

Include:

- A clear description of the problem.
- Steps to reproduce the issue.
- Expected behavior.
- Actual behavior.
- Relevant error messages or screenshots.

## 10. Thank You

Thank you for helping improve Novux.

Every contribution, whether large or small, helps the project grow.