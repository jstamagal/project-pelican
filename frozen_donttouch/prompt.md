## Directions





- **Do in order:**
0. Run make test and ensure perfect.
1. Check that the git sequence was followed by the agent last turn, if it wasn't, perform it.
2. Read /home/ronald_rump/project-pelican/single-line-prompts.txt
3. Read /home/ronald_rump/project-pelican/genres.txt
4. Remove 20 of the lowest effort, least interesting, most boring prompts. The prompts removed go into /home/ronald_rump/project-pelican/cooked-prompts.txt
5. Remove 5 of the lowest efort, least interesting and most boring genres.  They go into cooked-genres.txt
6. Keep it fresh (look at cooked-genres.txt) and add 10 new genres to genres.txt
7. Add 50 new unique prompts to single-line-prompts.txt
8. Run make test

## Git instructions
- git add *.txt
- git commit
