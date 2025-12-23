# Contributing to Crisp Nation Restaurant Management System

Thank you for your interest in contributing to Crisp Nation! This document provides guidelines and instructions for contributing to the project.

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- Git
- Basic knowledge of FastAPI and SQLAlchemy

### Setting Up Development Environment

1. **Fork and Clone**
   ```bash
   git clone https://github.com/YOUR_USERNAME/resturant-app.git
   cd resturant-app
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -e ".[dev]"  # Install development dependencies
   ```

4. **Set Up Environment Variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Run the Application**
   ```bash
   uvicorn app.main:app --reload
   ```

## 📝 Code Style Guidelines

### Python Code Style
- Follow [PEP 8](https://pep8.org/) style guide
- Use meaningful variable and function names
- Maximum line length: 100 characters
- Use type hints where appropriate

### Code Formatting
We use the following tools for code quality:
- **Black** - Code formatting
- **isort** - Import sorting
- **Flake8** - Linting
- **mypy** - Type checking

Run before committing:
```bash
black app/
isort app/
flake8 app/
mypy app/
```

### JavaScript/CSS
- Use consistent indentation (2 spaces)
- Use meaningful class and function names
- Add comments for complex logic
- Follow modern ES6+ syntax

## 🔧 Making Changes

### Branch Naming Convention
- `feature/description` - New features
- `fix/description` - Bug fixes
- `docs/description` - Documentation updates
- `refactor/description` - Code refactoring

### Commit Messages
Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Example:**
```
feat(menu): add image upload for menu items

- Implemented image upload endpoint
- Added validation for image types
- Updated menu schema to include image URL

Closes #123
```

## 🧪 Testing

### Running Tests
```bash
pytest
pytest --cov=app  # With coverage report
```

### Writing Tests
- Write tests for new features
- Ensure existing tests pass
- Aim for high code coverage
- Use descriptive test names

**Test file structure:**
```python
def test_feature_name_should_expected_behavior():
    # Arrange
    # Act
    # Assert
    pass
```

## 📋 Pull Request Process

1. **Update Documentation**
   - Update README.md if needed
   - Add docstrings to new functions/classes
   - Update CHANGELOG.md

2. **Create Pull Request**
   - Use the PR template
   - Provide clear description of changes
   - Link related issues
   - Add screenshots for UI changes

3. **Code Review**
   - Address review comments
   - Keep discussions professional and constructive
   - Be open to feedback

4. **Merge Requirements**
   - All tests must pass
   - Code review approval required
   - No merge conflicts
   - Documentation updated

## 🐛 Reporting Bugs

Use the bug report template when creating an issue. Include:
- Clear, descriptive title
- Steps to reproduce
- Expected vs actual behavior
- Screenshots if applicable
- Environment details (OS, Python version, etc.)

## 💡 Suggesting Features

Use the feature request template. Include:
- Clear description of the feature
- Use cases and benefits
- Possible implementation approach
- Any relevant examples or mockups

## 📚 Documentation

- Keep documentation up-to-date
- Use clear, concise language
- Include code examples where helpful
- Update API documentation for endpoint changes

## 🤝 Code of Conduct

### Our Standards
- Be respectful and inclusive
- Welcome newcomers
- Accept constructive criticism
- Focus on what's best for the community
- Show empathy towards others

### Unacceptable Behavior
- Harassment or discriminatory language
- Trolling or insulting comments
- Personal or political attacks
- Publishing others' private information
- Other unprofessional conduct

## 📞 Getting Help

- Check existing issues and documentation
- Ask questions in issue discussions
- Be patient and respectful when seeking help

## 🎉 Recognition

Contributors will be recognized in:
- CHANGELOG.md for significant contributions
- GitHub contributors page
- Special mentions in release notes

---

Thank you for contributing to Crisp Nation! 🍔
