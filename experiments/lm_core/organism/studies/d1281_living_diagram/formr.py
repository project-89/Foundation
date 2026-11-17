"""11.281: the 11.277 lattice (studies/d1277_form2d/form2d.py, imported unchanged) with the rule's r as an argument.
usage: formr.py R ARM START L T ETA KINIT DT STEPS SEED OUT.json   (the arguments after R are form2d.py's)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1277_form2d"))
import form2d  # noqa: E402

form2d.R_RULE = float(sys.argv[1])
sys.argv = [sys.argv[0]] + sys.argv[2:]
form2d.main()
