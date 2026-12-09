# -*- coding: utf-8 -*-
import io
import sys

from approvaltests import verify
from texttest_fixture import main

def test_gilded_rose_approvals():
    """Golden master : simule 30 jours sur l'inventaire de texttest_fixture
    et compare la sortie complète au fichier approuvé dans approved_files/.
    Le moindre changement de comportement fait échouer ce test."""
    orig_sysout = sys.stdout
    try:
        fake_stdout = io.StringIO()
        sys.stdout = fake_stdout
        sys.argv = ["texttest_fixture.py", 30]
        main()
        answer = fake_stdout.getvalue()
    finally:
        sys.stdout = orig_sysout

    verify(answer)

if __name__ == "__main__":
    test_gilded_rose_approvals()