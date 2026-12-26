# How to use:
import brakket
(define a file path here)
Brakket.execute(path)

The code will run as python using exec()

# Syntax
Brakket uses [] prefix tags. Brakket v1.0 currently only has 3 tags and $$ comments

[p]: Run code as native python

$$: A comment

[o]: print text, a variable, etc...

# Important Notes
Due to the structure of Brakket, it likely does not support indentation yet. That will be fixed though
File Size: ~2KB
Dependancies: Standard python libraries (pathlib)
