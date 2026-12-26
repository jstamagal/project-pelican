# Refresh the pelican prompts and genres

Work in `/home/ronald_rump/project-pelican`. Each run swaps out the dullest prompts and genres for better ones.

| File | Holds |
| --- | --- |
| `single-line-prompts.txt` | live prompts, one per line, each starting `Generate an SVG of ` |
| `genres.txt` | live genres, one per line |
| `cooked-prompts.txt` | retired prompts |
| `cooked-genres.txt` | retired genres |

## Do in order

1. Run `git status`. If a cut-off run left changes to these four files, run `make run-check` to see what is missing, finish that run from there (steps 5 to 10), and stop. If commits are only unpushed, push them and go on.
2. Read all of `single-line-prompts.txt` and `genres.txt`, and the cooked files if they exist. They are too big for one read: keep reading from where the output stops until you reach the last line.
3. Run `make test`.
4. If it fails, fix every line it reports before going on. For a repeat, rewrite the weaker live line into a different idea.
5. Move the 20 lowest effort, least interesting, most boring prompts from `single-line-prompts.txt` to the end of `cooked-prompts.txt`. Create the file if it is missing.
6. Move the 5 lowest effort, least interesting, most boring genres from `genres.txt` to the end of `cooked-genres.txt`. Create the file if it is missing.
7. Add 10 new genres to `genres.txt`. Keep it fresh: nothing that is already live or cooked.
8. Add 50 new, unique prompts to `single-line-prompts.txt`. Draw on many different genres from `genres.txt`, the 10 new ones included. Each prompt needs its own idea. An old prompt reworded, or with one detail swapped, is a repeat, even if the test misses it.
9. Run `make test` and `make run-check`. Fix what they report, and repeat until both pass. Do not edit the tests or the Makefile to get a pass.
10. Commit and push.

## Git

```sh
git add single-line-prompts.txt genres.txt cooked-prompts.txt cooked-genres.txt
git commit -m "Refresh prompts and genres"
git push
```

Leave out of `git add` any file that does not exist yet. Never force-push.
