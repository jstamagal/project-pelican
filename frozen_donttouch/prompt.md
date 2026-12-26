# Refresh the pelican prompts and genres

Work in `/home/ronald_rump/project-pelican`. Each run swaps out the dullest prompts and genres for better ones.

| File | Holds |
| --- | --- |
| `single-line-prompts.txt` | live prompts, one per line, each starting `Generate an SVG of ` |
| `genres.txt` | live genres, one per line |
| `cooked-prompts.txt` | retired prompts |
| `cooked-genres.txt` | retired genres |

## Do in order

1. Run `git status`. If the last run left changes to these four files uncommitted or unpushed, commit and push them as described under Git.
2. Run `make test`. If it fails, fix every line it reports before going on. For a repeat, rewrite the weaker live line into a different idea.
3. Read all of `single-line-prompts.txt` and `genres.txt`, and the cooked files if they exist.
4. Move the 20 lowest effort, least interesting, most boring prompts from `single-line-prompts.txt` to the end of `cooked-prompts.txt`. Create the file if it is missing.
5. Move the 5 lowest effort, least interesting, most boring genres from `genres.txt` to the end of `cooked-genres.txt`. Create the file if it is missing.
6. Add 10 new genres to `genres.txt`. Keep it fresh: nothing that is already live or cooked.
7. Add 50 new, unique prompts to `single-line-prompts.txt`. Each one needs its own idea. An old prompt reworded, or with one detail swapped, is a repeat, even if the test misses it.
8. Run `make test` again. Rewrite any new line it reports, and repeat until it passes. Do not edit the tests or the Makefile to get a pass.
9. Commit and push.

## Git

```sh
git add single-line-prompts.txt genres.txt cooked-prompts.txt cooked-genres.txt
git commit -m "Refresh prompts and genres"
git push
```

Leave out of `git add` any file that does not exist yet. Never force-push.
