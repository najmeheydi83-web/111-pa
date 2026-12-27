
S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (main)
$ git config user.name "najmeheydi"

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (main)
$ git config user.email "najmeheydi83@gmail.com"

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (main)
$ git add .

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (main)
$ git commit -m "create and save README"
[main (root-commit) d890c4a] create and save README
 1 file changed, 3 insertions(+)
 create mode 100644 README.md

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (main)
$ git push
info: please complete authentication in your browser...
Enumerating objects: 3, done.
Counting objects: 100% (3/3), done.
Delta compression using up to 4 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 279 bytes | 279.00 KiB/s, done.        
Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)       
To https://github.com/najmeheydi83-web/111-pa.git
 * [new branch]      main -> main

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (main)
$ git push
Everything up-to-date

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (main)
$ git switch -c feature/111-tests
Switched to a new branch 'feature/111-tests'

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)     
$ python -m pip install pytest
Collecting pytest
  Downloading pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
WARNING: Cache entry deserialization failed, entry ignored
Collecting colorama>=0.4 (from pytest)
  Using cached colorama-0.4.6-py2.py3-none-any.whl.metadata (17 kB)
Collecting iniconfig>=2 (from pytest)
  Downloading iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
Requirement already satisfied: packaging>=24 in C:\Users\S6-4\AppData\Local\Programs\Python\Python314\Lib\site-packages (from pytest) (26.2)
Collecting pluggy<2,>=1.6 (from pytest)
  Downloading pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)       
WARNING: Cache entry deserialization failed, entry ignored
Collecting pygments>=2.15 (from pytest)
  Downloading pygments-2.21.1-py3-none-any.whl.metadata (2.5 kB)    
Downloading pytest-9.2.0-py3-none-any.whl (411 kB)
Downloading pluggy-1.7.0-py3-none-any.whl (27 kB)
Using cached colorama-0.4.6-py2.py3-none-any.whl (25 kB)
Downloading iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
Downloading pygments-2.21.1-py3-none-any.whl (1.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.3/1.3 MB 1.4 MB/s  0:00:00Installing collected packages: pygments, pluggy, iniconfig, colorama, pytest
Successfully installed colorama-0.4.6 iniconfig-2.3.1 pluggy-1.7.0 pygments-2.21.1 pytest-9.2.0

[notice] A new release of pip is available: 26.1.1 -> 26.3.1    
[notice] To update, run: python.exe -m pip install --upgrade pip

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
======================= test session starts =======================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 2 items

test_parking.py .F                                           [100%]

============================ FAILURES =============================
_______________________ test_valid_code_111 _______________________ 

    def test_valid_code_111():
        assert not is_valid_code ("a" * 8)
>       assert is_valid_code ("a" * 9)
E       AssertionError: assert False
E        +  where False = is_valid_code(('a' * 9))

test_parking.py:14: AssertionError
===================== short test summary info =====================
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
=================== 1 failed, 1 passed in 0.24s ===================

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git add .

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ gt commit -m "add prking unit test"
bash: gt: command not found

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git commit -m "add prking unit test"
[feature/111-tests e77aded] add prking unit test
 4 files changed, 41 insertions(+)
 create mode 100644 __pycache__/parking.cpython-314.pyc
 create mode 100644 __pycache__/test_parking.cpython-314-pytest-9.2.0.pyc
 create mode 100644 parking.py
 create mode 100644 test_parking.py

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ /C:/Users/S6-4/Desktop/111-pa/111-pa/.venv/Scripts/python.exe -m python -m pip install pytest
bash: /C:/Users/S6-4/Desktop/111-pa/111-pa/.venv/Scripts/python.exe: No such file or directory

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 2 items / 1 error

=================================================== ERRORS ===================================================
_____________________________________ ERROR collecting test_discount.py ______________________________________ 
ImportError while importing test module 'C:\Users\S6-4\Desktop\111-pa\111-pa\test_discount.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
..\..\..\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
test_discount.py:1: in <module>
    from parking import member_discount
E   ImportError: cannot import name 'member_discount' from 'parking' (C:\Users\S6-4\Desktop\111-pa\111-pa\parking.py)
========================================== short test summary info =========================================== 
ERROR test_discount.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! 
============================================== 1 error in 0.25s ============================================== 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git add .

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git commit -m "add discount test "
[feature/111-tests 7e1b014] add discount test
 2 files changed, 7 insertions(+)
 create mode 100644 __pycache__/test_discount.cpython-314-pytest-9.2.0.pyc
 create mode 100644 test_discount.py

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 3 items

test_discount.py .                                                                                      [ 33%] 
test_parking.py .F                                                                                      [100%]

================================================== FAILURES ================================================== 
____________________________________________ test_valid_code_111 _____________________________________________ 

    def test_valid_code_111():
        assert not is_valid_code ("a" * 8)
>       assert is_valid_code ("a" * 9)
E       AssertionError: assert False
E        +  where False = is_valid_code(('a' * 9))

test_parking.py:14: AssertionError
========================================== short test summary info =========================================== 
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
======================================== 1 failed, 2 passed in 0.17s ========================================= 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git add .

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git commit -m "add discount test "implement member discount"
> 
> 
> "
error: pathspec 'member' did not match any file(s) known to git
error: pathspec 'discount


' did not match any file(s) known to git

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git commit -m "implement member discount"
[feature/111-tests 6f05b12] implement member discount
 2 files changed, 7 insertions(+), 1 deletion(-)     

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 3 items

test_discount.py .                                                                                      [ 33%] 
test_parking.py FF                                                                                      [100%]

================================================== FAILURES ================================================== 
____________________________________________ test_free_hours_111 _____________________________________________ 

    def test_free_hours_111():
        assert parking_fee(2) == 0
>       assert parking_fee(3) == 0
E       assert 1 == 0
E        +  where 1 = parking_fee(3)

test_parking.py:4: AssertionError
____________________________________________ test_valid_code_111 _____________________________________________ 

    def test_valid_code_111():
        assert not is_valid_code ("a" * 8)
>       assert is_valid_code ("a" * 9)
E       AssertionError: assert False
E        +  where False = is_valid_code(('a' * 9))

test_parking.py:14: AssertionError
========================================== short test summary info =========================================== 
FAILED test_parking.py::test_free_hours_111 - assert 1 == 0
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
======================================== 2 failed, 1 passed in 0.18s ========================================= 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 3 items

test_discount.py .                                                                                      [ 33%] 
test_parking.py FF                                                                                      [100%]

================================================== FAILURES ================================================== 
____________________________________________ test_free_hours_111 _____________________________________________ 

    def test_free_hours_111():
        assert parking_fee(2) == 0
>       assert parking_fee(3) == 0
E       assert 1 == 0
E        +  where 1 = parking_fee(3)

test_parking.py:4: AssertionError
____________________________________________ test_valid_code_111 _____________________________________________ 

    def test_valid_code_111():
        assert not is_valid_code ("a" * 8)
>       assert is_valid_code ("a" * 9)
E       AssertionError: assert False
E        +  where False = is_valid_code(('a' * 9))

test_parking.py:14: AssertionError
========================================== short test summary info =========================================== 
FAILED test_parking.py::test_free_hours_111 - assert 1 == 0
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
======================================== 2 failed, 1 passed in 0.18s ========================================= 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 3 items

test_discount.py .                                                                                      [ 33%]
test_parking.py FF                                                                                      [100%]

================================================== FAILURES ================================================== 
____________________________________________ test_free_hours_111 _____________________________________________ 

    def test_free_hours_111():
        assert parking_fee(0) == 0
        assert parking_fee(2) == 0
        assert parking_fee(3) == RATE
>       assert parking_fee(4) == RATE *4
E       assert 2 == (1 * 4)
E        +  where 2 = parking_fee(4)

test_parking.py:6: AssertionError
____________________________________________ test_valid_code_111 _____________________________________________ 

    def test_valid_code_111():
        assert not is_valid_code ("a" * 8)
>       assert is_valid_code ("a" * 9)
E       AssertionError: assert False
E        +  where False = is_valid_code(('a' * 9))

test_parking.py:14: AssertionError
========================================== short test summary info =========================================== 
FAILED test_parking.py::test_free_hours_111 - assert 2 == (1 * 4)
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
======================================== 2 failed, 1 passed in 0.18s ========================================= 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 3 items

test_discount.py .                                                                                      [ 33%] 
test_parking.py FF                                                                                      [100%]

================================================== FAILURES ================================================== 
____________________________________________ test_free_hours_111 _____________________________________________ 

    def test_free_hours_111():
        assert parking_fee(0) == 0
        assert parking_fee(2) == 0
        assert parking_fee(3) == RATE
        assert parking_fee(4) == RATE *2
>       assert parking_fee(6) == DAILY_CAP
E       assert 4 == 5
E        +  where 4 = parking_fee(6)

test_parking.py:7: AssertionError
____________________________________________ test_valid_code_111 _____________________________________________ 

    def test_valid_code_111():
        assert not is_valid_code ("a" * 8)
>       assert is_valid_code ("a" * 9)
E       AssertionError: assert False
E        +  where False = is_valid_code(('a' * 9))

test_parking.py:14: AssertionError
========================================== short test summary info =========================================== 
FAILED test_parking.py::test_free_hours_111 - assert 4 == 5
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
======================================== 2 failed, 1 passed in 0.18s ========================================= 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 3 items

test_discount.py .                                                                                      [ 33%] 
test_parking.py .F                                                                                      [100%]

================================================== FAILURES ================================================== 
____________________________________________ test_valid_code_111 _____________________________________________ 

    def test_valid_code_111():
        assert not is_valid_code ("a" * 8)
>       assert is_valid_code ("a" * 9)
E       AssertionError: assert False
E        +  where False = is_valid_code(('a' * 9))

test_parking.py:14: AssertionError
========================================== short test summary info =========================================== 
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
======================================== 1 failed, 2 passed in 0.17s ========================================= 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ python -m pytest
============================================ test session starts =============================================
platform win32 -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\S6-4\Desktop\111-pa\111-pa
collected 3 items

test_discount.py .                                                                                      [ 33%] 
test_parking.py .F                                                                                      [100%]

================================================== FAILURES ================================================== 
____________________________________________ test_valid_code_111 _____________________________________________ 

    def test_valid_code_111():
        assert not is_valid_code ("afdftyfy")
>       assert is_valid_code ("ahgfdsalk")
E       AssertionError: assert False
E        +  where False = is_valid_code('ahgfdsalk')

test_parking.py:14: AssertionError
========================================== short test summary info =========================================== 
FAILED test_parking.py::test_valid_code_111 - AssertionError: assert False
======================================== 1 failed, 2 passed in 0.17s ========================================= 

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git add .

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git commit -m "111 : all commit"
[feature/111-tests 8b4bc9c] 111 : all commit
 4 files changed, 9 insertions(+), 6 deletions(-)

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git push -u origin -all
error: did you mean `--all` (with two dashes)?

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$ git push -u origin --all
Enumerating objects: 25, done.
Counting objects: 100% (25/25), done.
Delta compression using up to 4 threads
Compressing objects: 100% (24/24), done.
Writing objects: 100% (24/24), 6.10 KiB | 568.00 KiB/s, done.
Total 24 (delta 12), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (12/12), done.
remote:
remote: Create a pull request for 'feature/111-tests' on GitHub by visiting:
remote:      https://github.com/najmeheydi83-web/111-pa/pull/new/feature/111-tests
remote:
To https://github.com/najmeheydi83-web/111-pa.git
 * [new branch]      feature/111-tests -> feature/111-tests
branch 'main' set up to track 'origin/main'.
branch 'feature/111-tests' set up to track 'origin/feature/111-tests'.

S6-4@SITE6-4 UCRT64 ~/Desktop/111-pa/111-pa (feature/111-tests)
$