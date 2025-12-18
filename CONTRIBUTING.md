# Contributing to Code & Cuisine Tutorial

Thank you for your interest in contributing to Code & Cuisine! This tutorial series aims to make data science education engaging, accessible, and fun through gamified learning.

## 🌟 How to Contribute

### Reporting Issues

If you find a bug, typo, or educational error:

1. **Check existing issues** to avoid duplicates
2. **Open a new issue** with:
   - Clear, descriptive title
   - Episode number and location
   - Expected vs actual behavior
   - Screenshots if applicable
   - Your environment (OS, Python version)

### Suggesting Enhancements

We welcome ideas for:
- New episodes or topics
- Improved explanations
- Additional exercises
- Better visualizations
- Dataset improvements

**Please open an issue first** to discuss major changes before investing time in implementation.

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Make your changes**
4. **Test thoroughly** (run `python test_tutorial.py`)
5. **Commit** with clear messages (`git commit -m 'Add amazing feature'`)
6. **Push** to your fork (`git push origin feature/AmazingFeature`)
7. **Open a Pull Request**

### Development Guidelines

#### Code Style
- Follow PEP 8 for Python code
- Use type hints where appropriate
- Add docstrings to all functions
- Keep functions focused and small

#### Educational Content
- **Accuracy is paramount** - double-check facts, formulas, and code
- **Explain the "why"** - don't just show how, explain why it matters
- **Use relatable examples** - tie concepts to the food truck narrative
- **Progressive complexity** - build on previous knowledge
- **Test your code** - all examples must run without errors

#### Documentation
- Update README.md if adding features
- Add new terms to docs/GLOSSARY.md
- Update docs/PARAMETER_GUIDE.md for new parameters
- Include comments for complex logic

#### Notebooks
- Clear all outputs before committing (use `nbstripout` if available)
- Use descriptive markdown headers
- Include learning objectives at the start
- Add achievements/XP rewards appropriately
- Test in Voila preview mode

### What We're Looking For

**High Priority:**
- Bug fixes
- Improved explanations for difficult concepts
- Additional practice exercises
- Accessibility improvements
- Translation to other languages

**Medium Priority:**
- New visualization examples
- Additional datasets
- Performance optimizations
- Code refactoring (with tests!)

**Low Priority:**
- Cosmetic changes
- Minor rewording (unless it improves clarity)

### Testing

Before submitting a PR:

```bash
# Activate virtual environment
.\.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

# Run tests
python test_tutorial.py

# Test specific episode in Voila
voila code-cuisine-tutorial/episodes/01_mayas_digital_kitchen_setup.ipynb
```

### Code Review Process

1. A maintainer will review your PR within 1 week
2. They may request changes or ask questions
3. Once approved, your PR will be merged
4. You'll be added to our contributors list! 🎉

### Educational Philosophy

When contributing, keep in mind our core principles:

1. **Learning by Doing** - Students should write code, not just read it
2. **Narrative Context** - Every concept should tie to Maya's journey
3. **Immediate Feedback** - Quizzes and achievements provide validation
4. **Scaffolding** - Each episode builds on previous knowledge
5. **Real-World Relevance** - Connect to actual data science work

### Episode Structure

Each episode should follow this pattern:

```markdown
# Episode Title

## Learning Objectives
(What students will be able to do)

## Story/Context
(Maya's situation, business problem)

## Concept Introduction
(Theory with examples)

## Hands-On Practice
(Students write code)

## Quiz/Challenge
(Validate understanding)

## Achievement Unlocked
(Reward progress)

## Summary
(Key takeaways)
```

### Need Help?

- **Questions?** Open a discussion issue
- **Stuck?** Tag @maintainers in your PR
- **Ideas?** We'd love to hear them in discussions

### Recognition

Contributors will be:
- Listed in README.md
- Mentioned in release notes
- Given credit in the specific episodes they improve

## 📜 Code of Conduct

Please note that this project follows our [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold this code.

## 🙏 Thank You!

Every contribution, no matter how small, makes this tutorial better for learners worldwide. We appreciate your time and expertise!

---

**Questions?** Feel free to reach out by opening an issue with the "question" label.

Happy contributing! 🚀
