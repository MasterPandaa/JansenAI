## Summary

<!-- Describe what changed and why. -->

## Type of Change

- [ ] Bug fix (`fix`)
- [ ] New feature (`feat`)
- [ ] Documentation or brand asset update (`docs`)
- [ ] Test or CI improvement (`test` / `chore`)

## Verification Evidence

Paste the output or summary from running:

```bash
python -m py_compile jansen.py jansen2.py tests/test_jansen.py
python -m unittest discover -s tests -v
```

## Checklist

- [ ] Changes are scoped to the stated task with zero unrelated rewrites.
- [ ] Relative links and image paths in modified Markdown files resolve cleanly.
- [ ] No secrets, tokens, or personal data are committed.
- [ ] Documentation (`README.md` / `CHANGELOG.md`) is updated if behavior changed.
