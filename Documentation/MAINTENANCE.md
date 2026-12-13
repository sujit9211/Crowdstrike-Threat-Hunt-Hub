# Maintenance

## Add or update a hunt

1. Add/edit the Markdown file in the appropriate topic folder.
2. Run `python scripts/build_indexes.py`.
3. Run `python scripts/validate_repo.py`.
4. Review generated changes with `git diff`.
5. Commit and push.

## Rename or move a hunt

Move the Markdown file, rerun the index builder, and inspect the old and new category indexes. Remove stale files only after reviewing the diff.

## Keep documentation current

Review links and product terminology periodically. CrowdStrike product features, event schemas, field names, and query syntax can change. Link to current official documentation and record the environment/date for tested queries.
