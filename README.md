# JSON Web Token Project

This assignment is broken up into two parts. In the first part of this assignment, we will decode, verify, and make an authorization check based on a signed JSON Web Token (JWT). After completing the first part, we will unit test the code for security violations.

## Part 1: JWT Decoder

Write a Python program that accepts as input a JWT. The program should then decode the token, verify the "signature", and throw an exception if the token does not contain the "Admin" role. If the JWT contains the "Admin" role, print a list of all claims present in the token. See details below.

### JWT Tokens

Before you will be able to test your code, you will need at least two JWT tokens: one that contains a claim for the "Admin" role, and one that does not.

A few points of note:

- You may use a token generator to generate a signed JWT, such as the one here:
http://jwtbuilder.jamiekurtz.com
- A JWT with the "Admin" role would have an "Additional Claim" of the format: 
  - Claim Type: Role
  - Value: Admin
- Take note of the Audience, Secret Key, and Algorithm (likely HS256) used when creating your JWTs, as you will need them for decoding

### Writing the Python Program

**Requirements:**

- Make your program flexible enough to be run with different parameters without needing to edit the Python code. In other words, your program should accept command line arguments. The `argparse` Python package may be helpful.
- The token should be taken in as input from the user (a flag like -i might be helpful). It is not necessary to parse it from an HTTP header (the most common scenario).
- Remember to validate the signature using the HMAC "secret" you used to generate the token.  An online validator can help make sure the token is correct. e.g. https://jwt.io.
- Code should be well-commented and functions should contain a docstring.

**Recommendations:**

- Write functions that perform exactly one job - giant monolithic functions will be harder to test in part 2. For example, maybe you would want to create a `check_admin()` function instead of building that logic into your `main()`.
- You may consider adding the argument to read in a JWT from a file instead of pasting the JWT as input - this is purely for your convenience when testing your code.
- For style points, use the `logging` package and methods instead of the `print()` function.
- When exiting code after an exception, consider using `sys.exit()` instead of `exit()`: https://www.geeksforgeeks.org/python-exit-commands-quit-exit-sys-exit-and-os-_exit/.


## Part 2: Unit Testing JWT Program

In this part of the assignment you will unit test your code for security violations.

Write a unit test that verifies the program in Part 1 for correctness.

1. Write a `pytest` unit test that verifies an exception is thrown if the user is not an admin. (Name this `test_main_not_admin()` for the sake of the autograder.)
2. Write a unit test that verifies an exception is not thrown if the user is an admin.
3. A new security requirement that the admin functionality not available on the weekends (to limit the window of vulnerability):
    - Modify the program to meet the new requirement.
    - Modify the unit tests from 1 & 2 to work appropriately based on the new requirement.
    - Write a unit test that verifies an exception is thrown if the user is an admin but the day is Sunday.

- You may rewrite/modify your JWT program from Part 1 as needed.
- You may need to introduce proper abstractions to make this work.
- You should implement **at least 10 unit tests total**.
- Your unit tests should acheive at least **80% coverage** of `jwt_verify.py`.
  - The simplest method may be to install the `pytest-cov` extension: https://pypi.org/project/pytest-cov/
  - Note that this does not say much about the *quality* of your tests, but it does ensure that most of your code is tested.

